package com.nakul.nuvio.guide

import android.content.Context
import org.json.JSONObject
import java.net.URL
import javax.net.ssl.HttpsURLConnection

internal object GuideSync {
    const val endpoint = "__GUIDE_ENDPOINT__"
    data class Session(val account: String, val token: String, val profile: Int)
    var current: () -> Session? = { null }

    fun prefs(context: Context, session: Session?, profile: Int) =
        context.getSharedPreferences("live-guide-" + (session?.account ?: "local") + "-" + profile, Context.MODE_PRIVATE)

    fun synchronize(context: Context, expected: Session) {
        val prefs = prefs(context, expected, expected.profile)
        fun request(method: String, data: JSONObject? = null): JSONObject {
            val session = requireNotNull(current())
            check(session.account == expected.account && session.profile == expected.profile)
            val c = URL(endpoint + "/v1/guide/" + expected.profile).openConnection() as HttpsURLConnection
            try {
                c.instanceFollowRedirects = false
                c.connectTimeout = 10000; c.readTimeout = 15000
                c.requestMethod = method
                c.setRequestProperty("Authorization", "Bearer " + session.token)
                if (data != null) {
                    c.doOutput = true
                    c.setRequestProperty("Content-Type","application/json")
                    c.outputStream.use { it.write(data.toString().toByteArray(Charsets.UTF_8)) }
                }
                check(c.responseCode == 200)
                return JSONObject(c.inputStream.bufferedReader().use { it.readText() })
            } finally { c.disconnect() }
        }
        for ((key,value) in prefs.all) {
            if (!key.startsWith("pending:") || value !is Boolean) continue
            request("PATCH", JSONObject().put("field",key.removePrefix("pending:")).put("value",value))
            synchronized(this) {
                if (prefs.getBoolean(key,!value) == value) prefs.edit().remove(key).commit()
            }
        }
        val remote = request("GET")
        synchronized(this) {
            val edit = prefs.edit()
            for (key in prefs.all.keys + remote.keys().asSequence().toSet()) {
                if (!(key.startsWith("fav:") || key in setOf("favoritesOnly","hideMissingListings","groupDuplicates"))) continue
                if (!prefs.contains("pending:" + key)) {
                    if (remote.has(key)) edit.putBoolean(key,remote.getBoolean(key)) else edit.remove(key)
                }
            }
            edit.commit()
        }
    }
}
