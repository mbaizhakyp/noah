"""Compress Helene's opening cycle into fixed map coordinates for a static replay."""
import json
from pathlib import Path
root = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((root/'web'/'data'/name).read_text())
def line(coords):
    return [[round((lon+84.56)*1250),round((34.24-lat)*1500)] for lon,lat in coords]
v=read('validation.json')
f=read('flood_20240926T12Z.geojson')['features']
data=dict(roads=[[r['properties']['t_uncertain'],r['properties']['t_flood'],line(r['geometry']['coordinates'])] for r in f],
          streams=[line(c) for r in read('streams.geojson')['features'] if (g:=r['geometry'])
                   for c in ([g['coordinates']] if g['type']=='LineString' else g['coordinates'])],validation=v)
(root/'replay'/'archive.js').write_text('const archive='+json.dumps(data,separators=(',',':'))+';')
