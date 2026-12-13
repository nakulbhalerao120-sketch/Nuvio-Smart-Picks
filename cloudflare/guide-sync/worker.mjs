import { resume } from "./resume.mjs";
import { setup } from "./setup.mjs";
const reply = (status, data) => Response.json(data, {status, headers: {"cache-control":"no-store"}});
const uuid = /^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/i;
export function valid(field, value) {
  if (field === "language") return typeof value === "string" && /^[a-zA-Z -]{0,32}$/.test(value);
  if (["groupDuplicates","hideMissingListings","favoritesOnly"].includes(field)) return typeof value === "boolean";
  return /^fav:[a-f0-9]{64}$/.test(field) && typeof value === "boolean";
}
export default {
  async fetch(req, env) {
    try {
      const path = new URL(req.url).pathname.match(/^\/v1\/guide\/([a-zA-Z0-9_-]{1,80})$/);
      const route = new URL(req.url).pathname;
      const source = route.match(/^\/v1\/resume\/([a-f0-9]{64})$/);
      const currentSetup = route === "/v1/setup";
      const previousSetup = route === "/v1/setup/previous";
      if (!source && !path && !currentSetup && !previousSetup) return reply(404,{error:"unknown route"});
      if (!(currentSetup ? ["GET","PUT","DELETE"] : previousSetup ? ["GET"] : ["GET","PATCH"]).includes(req.method)) return reply(405,{error:"unsupported method"});
      const token = req.headers.get("Authorization");
      if (!token || !/^Bearer [^\s]{1,8192}$/.test(token)) return reply(401,{error:"sign in"});
      if (!env.NUVIO_PUBLISHABLE_KEY?.trim()) return reply(503,{error:"auth unavailable", stage:"key_missing"});
      const auth = await fetch("https://api.nuvio.tv/auth/v1/user", {
        headers:{Authorization:token,apikey:env.NUVIO_PUBLISHABLE_KEY.trim()},redirect:"manual"
      }).catch(() => null);
      if (!auth) return reply(503,{error:"auth unavailable",stage:"auth_connection"});
      if (!auth.ok) {
        if ([401,403].includes(auth.status)) return reply(401,{error:"auth unavailable"});
        return reply(503,{error:"auth unavailable",stage:"auth_response",status:auth.status});
      }
      const identity = await auth.json().catch(() => null);
      if (!identity) return reply(503,{error:"auth unavailable",stage:"auth_format"});
      const {id} = identity;
      if (typeof id !== "string" || !uuid.test(id)) return reply(401,{error:"invalid account"});
      if (source) return await resume(req,env.GUIDE_DB,id,source[1]);
      if (currentSetup || previousSetup) return await setup(req, env, id, previousSetup);
      const profile = path[1];
      if (req.method === "PATCH") {
        const raw = await req.text();
        if (raw.length > 2048) return reply(413,{error:"one setting per request"});
        let change;
        try { change=JSON.parse(raw); } catch { return reply(400,{error:"invalid JSON"}); }
        if (!change || typeof change.field !== "string" || !valid(change.field,change.value)) return reply(400,{error:"invalid setting"});
        if (change.field.startsWith("fav:") && !change.value) {
          await env.GUIDE_DB.prepare("DELETE FROM guide_values WHERE account=? AND profile=? AND field=?").bind(id,profile,change.field).run();
        } else {
          await env.GUIDE_DB.prepare("INSERT INTO guide_values(account,profile,field,value) VALUES(?,?,?,?) ON CONFLICT(account,profile,field) DO UPDATE SET value=excluded.value")
            .bind(id,profile,change.field,JSON.stringify(change.value)).run();
        }
        return reply(200,{saved:true});
      }
      const {results}=await env.GUIDE_DB.prepare("SELECT field,value FROM guide_values WHERE account=? AND profile=?").bind(id,profile).all();
      return reply(200,Object.fromEntries(results.map(r=>[r.field,JSON.parse(r.value)])));
    } catch { return reply(503,{error:"service unavailable"}); }
  }
};
