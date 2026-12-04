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
