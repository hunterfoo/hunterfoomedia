// Only this exact endpoint is routed to Pages Functions. Public traffic can
// increment a fixed counter. No visitor row, URL, IP or request log is written.
const fields = new Map([
  ['visit','visits'], ['play','plays'], ['finish','completions'], ['book','booking_clicks']
]);
const digest = 'd48531b6dd7cb40acddda4f0061a113eb9a79a167069791522a0ce2a1b8829ce';
const headers = {'Cache-Control':'private, no-store','X-Robots-Tag':'noindex'};
const empty = status => new Response(null, {status, headers});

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
      const {results} = await db.prepare("SELECT sg_day,visits,plays,completions,booking_clicks FROM recruitment_daily WHERE sg_day GLOB '????-??-??' ORDER BY sg_day DESC").all();
      return Response.json({days:results},{headers});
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
  if (!live) return empty(204); // Preview does not access the production database.
  if (!db) return empty(503);
  // Signed-in operator smoke checks are kept entirely outside the day series.
  const qa = request.headers.has('Authorization');
  if (qa && !(await authorized(request))) return empty(403);
  const day = qa ? 'test' : new Date(Date.now()+28800000).toISOString().slice(0,10);
  try {
    await db.prepare('INSERT INTO recruitment_daily(sg_day,'+field+') VALUES (?,1) ON CONFLICT(sg_day) DO UPDATE SET '+field+'='+field+'+1').bind(day).run();
    return empty(204);
  } catch { return empty(503); }
}
