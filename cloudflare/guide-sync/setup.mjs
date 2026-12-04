const reply = (status, data) => Response.json(data, {status, headers: {"cache-control": "no-store"}});
const encoder = new TextEncoder();
const decode = value => Uint8Array.from(atob(value), char => char.charCodeAt(0));
function encode(bytes) {
  let raw = "";
  for (let i = 0; i < bytes.length; i += 8192) raw += String.fromCharCode(...bytes.subarray(i, i + 8192));
  return btoa(raw);
}

export async function setup(req, env, account, previous) {
  const db = env.GUIDE_DB;
  if (req.method === "DELETE") {
    await db.prepare("DELETE FROM playlist_setups WHERE account=?").bind(account).run();
    return reply(200, {deleted: true});
  }
  const secret = decode(env.SETUP_KEY);
  if (secret.length !== 32) throw Error("Invalid setup key");
  const key = await crypto.subtle.importKey("raw", secret, "AES-GCM", false, ["decrypt", "encrypt"]);
  const cipher = (iv, revision) => ({name: "AES-GCM", iv, additionalData: encoder.encode(account + "/" + revision)});
  if (req.method === "GET") {
    const row = await db.prepare("SELECT revision, encrypted, previous FROM playlist_setups WHERE account=?").bind(account).first();
    const envelope = previous ? row?.previous : row?.encrypted;
    if (!envelope) return reply(404, {error: "no saved setup"});
    const revision = row.revision - (previous ? 1 : 0);
    const [iv, bytes] = envelope.split(".");
    const plain = await crypto.subtle.decrypt(cipher(decode(iv), revision), key, decode(bytes));
    return reply(200, {data: JSON.parse(new TextDecoder().decode(plain)), revision, currentRevision: row.revision});
  }

  const reader = req.body?.getReader();
  if (!reader) return reply(400, {error: "missing setup"});
  const chunks = [];
  let size = 0;
  for (;;) {
    const {value, done} = await reader.read();
    if (done) break;
    size += value.length;
    if (size > 512 * 1024) { await reader.cancel(); return reply(413, {error: "setup too large"}); }
    chunks.push(value);
  }
  let body;
  try { body = JSON.parse(await new Blob(chunks).text()); } catch { return reply(400, {error: "invalid JSON"}); }
  const base = body?.baseRevision;
  if (!Number.isSafeInteger(base) || base < 0 || !body.data || typeof body.data !== "object" || Array.isArray(body.data))
    return reply(400, {error: "invalid setup"});
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const encrypted = await crypto.subtle.encrypt(cipher(iv, base + 1), key, encoder.encode(JSON.stringify(body.data)));
  const envelope = encode(iv) + "." + encode(new Uint8Array(encrypted));
  const result = base === 0
    ? await db.prepare("INSERT INTO playlist_setups(account,revision,encrypted) VALUES(?,1,?) ON CONFLICT DO NOTHING").bind(account,envelope).run()
    : await db.prepare("UPDATE playlist_setups SET previous=encrypted, encrypted=?, revision=revision+1 WHERE account=? AND revision=?").bind(envelope,account,base).run();
  return result.meta.changes === 1 ? reply(200, {revision: base + 1}) : reply(409, {error: "setup changed"});
}
