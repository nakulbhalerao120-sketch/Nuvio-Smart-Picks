// Accept only one-way source identifiers. Never receive a URL, title, or request headers.
export async function resume(req, db, account, media) {
  const reply = (status, body = "") => new Response(body, {status, headers: {"cache-control":"no-store"}});
  const cutoff = Date.now() - 90 * 86400000;
  if (req.method === "GET") {
    const row = await db.prepare("SELECT fingerprints FROM resume_sources WHERE account=? AND media=? AND saved>=?")
      .bind(account,media,cutoff).first();
    return row ? reply(200,row.fingerprints) : reply(404);
  }
  if (req.method !== "PATCH") return reply(405);
  const data = await req.text();
  const values = data.split(",");
  if (values.length !== 5 || !values.some(Boolean) || !values.every(v => !v || /^[a-f0-9]{64}$/.test(v))) return reply(400);
  await db.prepare("INSERT INTO resume_sources(account,media,fingerprints,saved) VALUES(?,?,?,?) ON CONFLICT(account,media) DO UPDATE SET fingerprints=excluded.fingerprints,saved=excluded.saved")
    .bind(account,media,data,Date.now()).run();
  await db.prepare("DELETE FROM resume_sources WHERE account=? AND (saved<? OR media IN (SELECT media FROM resume_sources WHERE account=? ORDER BY saved DESC LIMIT -1 OFFSET 300))")
    .bind(account,cutoff,account).run();
  return reply(200);
}
