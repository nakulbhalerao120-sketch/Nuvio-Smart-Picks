import assert from "node:assert/strict";
import {test} from "node:test";
import {DatabaseSync} from "node:sqlite";
import {readFileSync} from "node:fs";
import {setup} from "./setup.mjs";

test("setup saves are encrypted, revision-checked, restorable, and account-scoped", async () => {
  const db = new DatabaseSync(":memory:");
  db.exec(readFileSync(new URL("./migrations/0002_playlist_setups.sql", import.meta.url), "utf8"));
  const env = {
    SETUP_KEY: Buffer.from(crypto.getRandomValues(new Uint8Array(32))).toString("base64"),
    GUIDE_DB: {prepare(sql) {
      const statement = db.prepare(sql);
      return {bind(...values) { return {
        first: () => statement.get(...values),
        run: () => ({meta: statement.run(...values)})
      }; }};
    }}
  };
  const user = "account-a";
  const request = (method, body, previous = false, account = user) =>
    setup(new Request("https://example.test/v1/setup", {method, body: JSON.stringify(body)}), env, account, previous);
  const data = {provider: "example-login-fixture"};
  assert.equal((await request("PUT", {baseRevision: 0, data})).status, 200);
  assert.ok(!db.prepare("SELECT encrypted FROM playlist_setups").get().encrypted.includes(data.provider));
  assert.equal((await request("PUT", {baseRevision: 0, data})).status, 409);
  assert.equal((await request("GET", undefined, false, "account-b")).status, 404);
  assert.equal((await request("PUT", {baseRevision: 1, data: {channels: 2}})).status, 200);
  assert.deepEqual((await (await request("GET", undefined, true)).json()).data, data);
  assert.equal((await request("DELETE")).status, 200);
  assert.equal((await request("GET")).status, 404);
});

import {resume} from "./resume.mjs";
import worker from "./worker.mjs";
test("resume isolates accounts and episodes, replaces a previous choice and rejects raw links", async () => {
  const sql = new DatabaseSync(":memory:");
  sql.exec(readFileSync(new URL("./migrations/0003_resume_sources.sql",import.meta.url),"utf8"));
  const db = {prepare(query) {const stmt=sql.prepare(query);return {bind(...args) {return {first:()=>stmt.get(...args), run:()=>stmt.run(...args)};}};}};
  const key="a".repeat(64);
  const call=(account,media,body)=>resume(new Request("https://example.org",{method:body?"PATCH":"GET",body}),db,account,media);
  assert.equal((await worker.fetch(new Request("https://example.org/v1/resume/"+key),{})).status,401);
  assert.equal((await call("a",key,"https://example.org/movie,,,,")).status,400);
  assert.equal((await call("a",key,key+",,,,")).status,200);
  assert.equal((await call("b",key)).status,404);
  assert.equal((await call("a","b".repeat(64))).status,404);
  await call("a",key,",,"+key+",,");
  assert.equal(await (await call("a",key)).text(),",,"+key+",,");
  sql.exec("UPDATE resume_sources SET saved=0");
  assert.equal((await call("a",key)).status,404);
});
