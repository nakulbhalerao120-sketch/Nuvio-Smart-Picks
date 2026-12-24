package com.nakul.nuvio.guide

import android.app.Activity
import android.graphics.Typeface
import android.view.Gravity
import android.view.View
import android.view.ViewGroup
import android.os.Bundle
import android.net.Uri
import android.widget.*
import android.text.Editable
import android.text.TextWatcher
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone
import java.util.concurrent.Executors

private data class Programme(val title: String, val start: Long, val end: Long)
private data class Channel(val key: String, val name: String, val shows: List<Programme>, val streams: String, val language: String)

class ChannelGuide : Activity() {
    private val worker = Executors.newSingleThreadExecutor()
    private val channels = linkedMapOf<String, Channel>()
    private lateinit var query: EditText
    private val tv by lazy { intent.getBooleanExtra("tvGuide", false) }
    private val adapter = object : BaseAdapter() {
        override fun getCount() = visible.size
        override fun getItem(position: Int) = visible[position]
        override fun getItemId(position: Int) = position.toLong()
        override fun getView(position: Int, convertView: View?, parent: ViewGroup): View {
            val group = getItem(position)
            val row = (convertView as? LinearLayout) ?: LinearLayout(this@ChannelGuide)
            row.removeAllViews()
            row.orientation = if (tv) LinearLayout.HORIZONTAL else LinearLayout.VERTICAL
            row.gravity = Gravity.CENTER_VERTICAL
            row.setPadding(dp(12), dp(10), dp(12), dp(10))
            val now = System.currentTimeMillis()
            val station = group.first()
            val favourite = group.any { preferences.getBoolean(favorite(it), false) }
            val name = label(if (favourite) "★ " + station.name else station.name, 16)
            name.setTypeface(null, Typeface.BOLD)
            if (tv) {
                row.addView(name, LinearLayout.LayoutParams(dp(160), -2))
                val end = windowStart + 90 * 60000L
                val shows = group.maxByOrNull { channel -> channel.shows.count { it.end > windowStart && it.start < end } }?.shows.orEmpty()
                var cursor = windowStart
                fun cell(title: String, until: Long) {
                    val minutes = (until - cursor) / 60000f
                    if (minutes <= 0) return
                    val text = label(title, 14).apply { maxLines = 2; ellipsize = android.text.TextUtils.TruncateAt.END }
                    row.addView(text, LinearLayout.LayoutParams(0, -2, minutes))
                    cursor = until
                }
                for (show in shows) {
                    if (show.end <= cursor) continue
                    if (show.start >= end) break
                    if (show.start > cursor) cell("—", show.start)
                    cell(show.title, minOf(show.end, end))
                }
                if (cursor < end) cell("—", end)
            } else {
                row.addView(name)
                val shows = group.firstOrNull { channel -> channel.shows.any { it.end > now } }?.shows.orEmpty()
                shows.lastOrNull { it.start <= now && now < it.end }?.let { row.addView(label(it.title, 15)) }
                shows.firstOrNull { it.start > now }?.let { row.addView(label(clock(it.start) + "  " + it.title, 13)) }
            }
            return row
        }
    }
    private var windowStart = 0L
    private lateinit var timeHeader: LinearLayout
    private fun dp(value: Int) = (resources.displayMetrics.density * value + 0.5f).toInt()
    private fun label(value: String, size: Int) = TextView(this).apply {
        text = value
        textSize = size.toFloat()
        setPadding(dp(4), dp(2), dp(4), dp(2))
    }
    private fun clock(time: Long) = android.text.format.DateFormat.getTimeFormat(this).format(Date(time))
    private lateinit var status: TextView
    private val syncWorker = Executors.newSingleThreadExecutor()
    private val syncing = java.util.concurrent.atomic.AtomicBoolean(false)
    private val owner by lazy { GuideSync.current() }
    private val preferences by lazy { GuideSync.prefs(this, owner, intent.getIntExtra("profile",0)) }
    private fun sync() {
        val session = owner ?: return
        if (!preferences.getBoolean("setupSync",false) || GuideSync.endpoint.isEmpty() || !syncing.compareAndSet(false,true)) return
        syncWorker.execute {
            try { GuideSync.synchronize(this,session); runOnUiThread { if (!isDestroyed) render() } }
            catch (_: Exception) { runOnUiThread { if (!isDestroyed) status.text = "Sync unavailable · changes saved on this device" } }
            finally { syncing.set(false) }
        }
    }
    private fun change(key: String, value: Boolean) {
        synchronized(GuideSync) { preferences.edit().putBoolean(key,value).putBoolean("pending:" + key,value).apply() }
        render(); sync()
    }
    private fun favorite(channel: Channel): String = "fav:" + java.security.MessageDigest.getInstance("SHA-256")
        .digest(channel.key.toByteArray(Charsets.UTF_8)).joinToString("") { "%02x".format(it) }
    private var failures = 0
    private var visible = emptyList<List<Channel>>()
    private var playback = false
    private var session = 0
    private lateinit var guideLayout: LinearLayout
    private var video: VideoView? = null
    private val playbackWorker = Executors.newSingleThreadExecutor()
    private val refresh = object : Runnable {
        override fun run() { render(); sync(); status.postDelayed(this, 60000) }
    }

    override fun onCreate(state: Bundle?) {
        super.onCreate(state)
        val layout = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; isFocusableInTouchMode = true }
        status = TextView(this)
        query = EditText(this).apply { hint = "Search channels"; setSingleLine() }
        val list = ListView(this)
        list.setDrawSelectorOnTop(true)
        list.adapter = adapter
        guideLayout = layout
        list.setOnItemClickListener { _, _, position, _ -> visible.getOrNull(position)?.let(::tune) }
        list.setOnItemLongClickListener { _, _, i, _ ->
            visible.getOrNull(i)?.firstOrNull()?.let { ch ->
                val key = favorite(ch)
                change(key,!preferences.getBoolean(key,false))
            }
            true
        }
        val settings = Button(this).apply { text = "Guide settings"; setOnClickListener {
            val keys = listOf("groupDuplicates","hideMissingListings","favoritesOnly","setupSync")
            val labels = arrayOf("Group duplicate channels","Hide channels without listings","Favorites only","Setup Sync")
            android.app.AlertDialog.Builder(this@ChannelGuide).setTitle("Guide settings")
                .setMultiChoiceItems(labels,keys.map { preferences.getBoolean(it,it=="groupDuplicates") }.toBooleanArray()) { _,i,on ->
                    if (keys[i]=="setupSync") {
                        if (on && (GuideSync.endpoint.isBlank() || owner==null)) {
                            Toast.makeText(this@ChannelGuide,"Setup Sync needs sign-in and a configured sync server",Toast.LENGTH_LONG).show()
                        } else { preferences.edit().putBoolean("setupSync",on).apply(); sync() }
                    } else change(keys[i],on)
                }.setPositiveButton("Done",null).show()
        } }
        val toolbar = LinearLayout(this).apply { gravity = Gravity.CENTER_VERTICAL }
        toolbar.addView(label("Live TV", 26), LinearLayout.LayoutParams(0, -2, 1f))
        toolbar.addView(settings)
        layout.addView(toolbar)
        layout.addView(status); layout.addView(query)
        timeHeader = LinearLayout(this).apply { setPadding(dp(12), 0, dp(12), 0) }
        if (tv) layout.addView(timeHeader)
        layout.addView(list); setContentView(layout)
        layout.requestFocus()
        query.addTextChangedListener(object : TextWatcher {
            override fun afterTextChanged(s: Editable?) = render()
            override fun beforeTextChanged(s: CharSequence?, start: Int, count: Int, after: Int) {}
            override fun onTextChanged(s: CharSequence?, start: Int, before: Int, count: Int) {}
        })
        status.text = "Loading channel guide…"
        val sources = intent.getStringArrayListExtra("sources").orEmpty().distinct()
        sync()
        status.postDelayed(refresh, 60000)
        worker.execute {
            sources.forEach { source ->
                try { load(source) } catch (_: Exception) { runOnUiThread { failures++; render() } }
            }
            runOnUiThread { if (!isDestroyed) render() }
        }
    }

    private fun load(source: String) {
        val uri = Uri.parse(source)
        require(uri.scheme in setOf("http", "https"))
        val base = uri.buildUpon().clearQuery().fragment(null).build().toString().removeSuffix("/manifest.json").trimEnd('/')
        fun endpoint(path: String) = base + "/" + path + (uri.encodedQuery?.let { "?" + it } ?: "")
        val manifest = read(endpoint("manifest.json"))
        val date = SimpleDateFormat("yyyy-MM-dd", Locale.US).apply { timeZone = TimeZone.getTimeZone("UTC") }.format(Date())
        val catalogs = manifest.optJSONArray("catalogs") ?: return
        for (catalog in objects(catalogs)) {
            val type = catalog.optString("type")
            if (type.lowercase() !in setOf("tv","channel","channels","live")) continue
            val extras = objects(catalog.optJSONArray("extra")).map { it.optString("name") }.toMutableSet()
            val supported = catalog.optJSONArray("extraSupported")
            if (supported != null) for (i in 0 until supported.length()) extras.add(supported.optString(i))
            val path = "catalog/" + Uri.encode(type) + "/" + Uri.encode(catalog.optString("id"))
            var skip = 0
            val seen = HashSet<String>()
            for (page in 0 until 150) {
                if (Thread.currentThread().isInterrupted) return
                val params = mutableListOf<String>()
                if ("date" in extras) params.add("date=" + date)
                if (skip > 0 || "limit" in extras) params.add("skip=" + skip)
                if ("limit" in extras) params.add("limit=1000")
                val payload = read(endpoint(path + (if (params.isEmpty()) "" else "/" + params.joinToString("&")) + ".json"))
                val entries = payload.optJSONArray("metasDetailed") ?: payload.optJSONArray("metas") ?: break
                val batch = objects(entries).mapNotNull { meta ->
                    val id = meta.optString("id")
                    val name = meta.optString("name")
                    if (name.isBlank() || id.isBlank() || !seen.add(id)) return@mapNotNull null
                    val shows = objects(meta.optJSONArray("videos")).mapNotNull { video ->
                        val start = timestamp(video.optString("startTime")) ?: return@mapNotNull null
                        val end = timestamp(video.optString("endTime")) ?: return@mapNotNull null
                        val title = video.optString("title").ifBlank { video.optString("name") }
                        if (end > start && title.isNotBlank()) Programme(title,start,end) else null
                    }.sortedBy { it.start }
                    Channel(manifest.optString("id") + "|" + type + "|" + id, name, shows,
                        endpoint("stream/" + Uri.encode(type) + "/" + Uri.encode(id) + ".json"),
                        meta.optString("language").trim().lowercase(Locale.ROOT))
                }
                if (batch.isEmpty()) break
                runOnUiThread { if (!isDestroyed) { batch.forEach { channels[it.key] = it }; render() } }
                if ("skip" !in extras && "limit" !in extras && "date" !in extras) break
                skip += entries.length()
                Thread.sleep(5000)
            }
        }
    }
    private fun render() {
        val now = System.currentTimeMillis()
        visible = channels.values.filter { it.name.contains(query.text, ignoreCase = true) }
            .groupBy { channel ->
                if (!preferences.getBoolean("groupDuplicates",true) || channel.language.isBlank()) channel.key
                else channel.name.lowercase(Locale.ROOT).trim() + "|" + channel.language
            }.values.filter { group ->
                (!preferences.getBoolean("favoritesOnly",false) || group.any { preferences.getBoolean(favorite(it),false) }) &&
                (!preferences.getBoolean("hideMissingListings",false) || group.any { it.shows.any { show -> show.end > now } })
            }.sortedBy { it.first().name.lowercase(Locale.ROOT) }
        if (tv) {
            windowStart = now - now % (30 * 60000L)
            timeHeader.removeAllViews()
            timeHeader.addView(label("Channel", 14), LinearLayout.LayoutParams(dp(160), -2))
            repeat(3) { slot ->
                timeHeader.addView(label(clock(windowStart + slot * 30 * 60000L), 14), LinearLayout.LayoutParams(0, -2, 1f))
            }
        }
        status.text = "Live TV guide · " + channels.size + " channels" + if (failures > 0) " · Some listings unavailable" else ""
        adapter.notifyDataSetChanged()
    }
    private data class Feed(val uri: Uri, val headers: Map<String, String>)

    private fun tune(group: List<Channel>) {
        val request = ++session
        status.text = "Opening " + group.first().name
        playbackWorker.execute {
            val feeds = group.flatMap { channel ->
                try {
                    objects(read(channel.streams).optJSONArray("streams")).mapNotNull { stream ->
                        val uri = Uri.parse(stream.optString("url"))
                        if (uri.scheme !in setOf("http","https")) return@mapNotNull null
                        val requestHeaders = stream.optJSONObject("behaviorHints")?.optJSONObject("proxyHeaders")?.optJSONObject("request")
                        val headers = requestHeaders?.keys()?.asSequence()?.associateWith { requestHeaders.getString(it) }.orEmpty()
                        Feed(uri, headers)
                    }
                } catch (_: Exception) { emptyList() }
            }.distinct()
            runOnUiThread {
                if (request != session || isFinishing || isDestroyed) return@runOnUiThread
                if (feeds.isEmpty()) { status.text = "No playable source for " + group.first().name; return@runOnUiThread }
                playback = true
                play(feeds, 0, request)
            }
        }
    }

    private fun play(feeds: List<Feed>, index: Int, request: Int) {
        if (session != request) return
        video?.stopPlayback()
        if (index >= feeds.size) {
            closePlayer()
            Toast.makeText(this, "All available sources failed", Toast.LENGTH_LONG).show()
            return
        }
        val view = VideoView(this)
        video = view
        setContentView(view)
        val started = android.os.SystemClock.elapsedRealtime()
        var lastProgress = started
        var previous = -1
        var advanced = false
        fun next() {
            if (!advanced && session == request && video === view) {
                advanced = true
                view.post { if (video === view && session == request) play(feeds, index + 1, request) }
            }
        }
        var prepared = false
        var buffering = true
        view.setOnPreparedListener {
            prepared = true
            buffering = false
            lastProgress = android.os.SystemClock.elapsedRealtime()
            view.start()
        }
        view.setOnInfoListener { _, info, _ ->
            when (info) {
                android.media.MediaPlayer.MEDIA_INFO_BUFFERING_START -> { buffering = true; lastProgress = android.os.SystemClock.elapsedRealtime() }
                android.media.MediaPlayer.MEDIA_INFO_BUFFERING_END -> { buffering = false; lastProgress = android.os.SystemClock.elapsedRealtime() }
            }
            false
        }
        view.setOnErrorListener { _, _, _ -> next(); true }
        view.setOnCompletionListener { next() }
        try { view.setVideoURI(feeds[index].uri, feeds[index].headers); view.start() }
        catch (_: RuntimeException) { next() }
        view.postDelayed(object : Runnable {
            override fun run() {
                if (request != session || video !== view || advanced) return
                val now = android.os.SystemClock.elapsedRealtime()
                val position = view.currentPosition
                if (position != previous) { previous = position; lastProgress = now }
                if ((!prepared || buffering || position > 0) && now - lastProgress >= 20000) next()
                else view.postDelayed(this, 1000)
            }
        }, 1000)
    }

    private fun closePlayer() {
        session++
        val old = video
        video = null
        old?.stopPlayback()
        playback = false
        setContentView(guideLayout)
        render()
    }

    override fun onBackPressed() {
        if (playback) closePlayer() else { session++; super.onBackPressed() }
    }
    override fun onStop() { if (playback) closePlayer() else session++; super.onStop() }

    private fun read(url: String): JSONObject {
        val c = URL(url).openConnection() as HttpURLConnection
        try {
            c.connectTimeout = 10000; c.readTimeout = 15000
            return c.inputStream.bufferedReader().use { reader ->
                val chars = CharArray(8192)
                val data = StringBuilder()
                while (true) {
                    val n = reader.read(chars)
                    if (n < 0) break
                    require(data.length + n <= 8 * 1024 * 1024)
                    data.append(chars, 0, n)
                }
                JSONObject(data.toString())
            }
        } finally { c.disconnect() }
    }
    private fun objects(a: JSONArray?) = (0 until (a?.length() ?: 0)).mapNotNull { a?.optJSONObject(it) }
    private fun timestamp(s: String): Long? {
        s.toLongOrNull()?.let { return if (it < 100000000000L) it * 1000L else it }
        return runCatching { java.time.Instant.parse(s).toEpochMilli() }.getOrNull()
    }
    override fun onDestroy() { status.removeCallbacks(refresh); worker.shutdownNow(); syncWorker.shutdownNow(); playbackWorker.shutdownNow(); super.onDestroy() }
}
