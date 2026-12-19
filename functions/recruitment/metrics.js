// Only this exact endpoint is routed to Pages Functions. Public traffic can
// increment a fixed counter. No visitor row, URL, IP or request log is written.
const fields = new Map([
  ['visit','visits'], ['play','plays'], ['finish','completions'], ['book','booking_clicks']
]);
const digest = 'd48531b6dd7cb40acddda4f0061a113eb9a79a167069791522a0ce2a1b8829ce';
const headers = {'Cache-Control':'private, no-store','X-Robots-Tag':'noindex'};
const empty = status => new Response(null, {status, headers});
const createCampaigns = `CREATE TABLE IF NOT EXISTS recruitment_campaign_daily (
  sg_day TEXT NOT NULL, campaign TEXT NOT NULL CHECK(campaign IN ('agency01','agency02')),
  visits INTEGER NOT NULL DEFAULT 0, plays INTEGER NOT NULL DEFAULT 0,
  completions INTEGER NOT NULL DEFAULT 0, booking_clicks INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(sg_day,campaign))`;
const columns = 'sg_day,visits,plays,completions,booking_clicks';

async function authorized(request) {
  const auth = request.headers.get('Authorization');
  if (!/^Bearer [a-f0-9]{64}$/.test(auth || '')) return false;
  const buf = await crypto.subtle.digest('SHA-256',new TextEncoder().encode(auth.slice(7)));
  return Array.from(new Uint8Array(buf), n => n.toString(16).padStart(2,'0')).join('') === digest;
}
export async function onRequest({request,env}) {
  const url = new URL(request.url);
  if (url.pathname !== '/recruitment/metrics' || url.search) return empty(404);
  const live = url.origin === 'https://www.hunterfoomedia.com';
  const db = env.RECRUITMENT_METRICS;
  if (request.method === 'GET') {
    if (!live || !(await authorized(request))) return empty(404);
    if (!db) return empty(503);
    try {
      const qa = request.headers.get('X-HFM-QA') === '1';
      const where = qa ? "sg_day='test'" : "sg_day GLOB '????-??-??'";
      const [daily,byCampaign] = await db.batch([
        db.prepare('SELECT '+columns+' FROM recruitment_daily WHERE '+where+' ORDER BY sg_day DESC'),
        db.prepare('SELECT '+columns+',campaign FROM recruitment_campaign_daily WHERE '+where+' ORDER BY sg_day DESC,campaign')
      ]);
      return Response.json({days:daily.results,campaigns:byCampaign.results},{headers});
    } catch { return empty(503); }
  }
  if (request.method !== 'POST') return empty(405);
  if (request.headers.get('Origin') !== url.origin ||
      request.headers.get('X-HFM-Stats') !== '1' ||
      request.headers.get('Sec-Fetch-Site') === 'cross-site') return empty(403);
  const size = Number(request.headers.get('Content-Length'));
  if (size < 4 || size > 6 || !Number.isInteger(size)) return empty(400);
  const field = fields.get(await request.text());
  if (!field) return empty(400);
  const campaign = request.headers.get('X-HFM-Campaign');
  if (campaign !== null && campaign !== 'agency01' && campaign !== 'agency02') return empty(400);
  if (!live) return empty(204); // Preview does not access the production database.
  if (!db) return empty(503);
  // Signed-in operator smoke checks are kept entirely outside the day series.
  const qa = request.headers.has('Authorization');
  if (qa && !(await authorized(request))) return empty(403);
  const day = qa ? 'test' : new Date(Date.now()+28800000).toISOString().slice(0,10);
  try {
    const total = db.prepare('INSERT INTO recruitment_daily(sg_day,'+field+') VALUES (?,1) ON CONFLICT(sg_day) DO UPDATE SET '+field+'='+field+'+1').bind(day);
    if (campaign) {
      if (qa) await db.prepare(createCampaigns).run();
      const detail = db.prepare('INSERT INTO recruitment_campaign_daily(sg_day,campaign,'+field+') VALUES (?,?,1) ON CONFLICT(sg_day,campaign) DO UPDATE SET '+field+'='+field+'+1').bind(day,campaign);
      // D1 commits the daily and campaign counters in one transaction.
      await db.batch([total,detail]);
    } else await total.run();
    return empty(204);
  } catch { return empty(503); }
}
