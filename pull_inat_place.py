import csv, json, os, sys, time, urllib.request, urllib.parse

out_path, place_id, d1, d2, quality = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5]
fields = ['obs_id', 'user_id', 'taxon_id', 'taxon_name', 'taxon_rank', 'iconic_taxon', 'observed_on',
          'created_at', 'lat', 'lng', 'obscured', 'quality_grade']

def get(**params):
    url = 'https://api.inaturalist.org/v1/observations?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': 'cse258-coursework-explore'})
    for attempt in range(8):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as e:
            print('retry', attempt, e, flush=True)
            time.sleep(15 * (attempt + 1))
    raise RuntimeError('giving up after retries')

last_id, n = 0, 0
if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
    with open(out_path) as f:
        rows = list(csv.reader(f))[1:]
    n = len(rows)
    if rows:
        last_id = int(rows[-1][0])
    print('resuming after obs_id', last_id, 'with', n, 'rows', flush=True)
    f = open(out_path, 'a', newline='')
    w = csv.writer(f)
else:
    f = open(out_path, 'w', newline='')
    w = csv.writer(f)
    w.writerow(fields)

total = None
while True:
    data = get(place_id=place_id, d1=d1, d2=d2, quality_grade=quality, verifiable='true',
               order_by='id', order='asc', id_above=last_id, per_page=200)
    if total is None:
        total = data['total_results'] + n
        print('expected total ~', total, flush=True)
    res = data['results']
    if not res:
        break
    for o in res:
        t = o.get('taxon') or {}
        coords = (o.get('geojson') or {}).get('coordinates') or [None, None]
        w.writerow([o['id'], o['user']['id'], t.get('id'), t.get('name'), t.get('rank'),
                    t.get('iconic_taxon_name'), o.get('observed_on'), o.get('created_at'),
                    coords[1], coords[0], o.get('obscured'), o.get('quality_grade')])
    f.flush()
    n += len(res)
    last_id = res[-1]['id']
    if n % 20000 < 200:
        print('rows', n, flush=True)
    time.sleep(1.1)
f.close()
print('done', n, flush=True)
