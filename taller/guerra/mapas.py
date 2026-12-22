import json,math,sys
d=json.load(open(sys.argv[1]))
def path(b,k,lat0,skip=.05):
    lo0,lo1,la0,la1=b;cx=(lo0+lo1)/2;cy=(la0+la1)/2;c=math.cos(math.radians(lat0));out={}
    for f in d['features']:
        g=f['geometry']
        if not g: continue
        P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']] if g['type']=='Polygon' else []
        s='';hit=0
        for poly in P:
            r=poly[0];xs=[p[0] for p in r];ys=[p[1] for p in r]
            if max(xs)<lo0-3 or min(xs)>lo1+3 or max(ys)<la0-3 or min(ys)>la1+3: continue
            if (max(xs)-min(xs))*(max(ys)-min(ys))<skip: continue
            q=[];
            for x,y in r:
                a=round((x-cx)*c*k);e=round((cy-y)*k)
                if not q or abs(q[-1][0]-a)+abs(q[-1][1]-e)>=3: q.append((a,e))
            if len(q)>3: s+='M'+'L'.join(f'{a} {e}' for a,e in q)+'Z';hit=1
        if hit:
            n=str(f['properties'].get('NAME'));out[n]=out.get(n,'')+s
    return out
R={'asia':path((92,152,12,58),26,40),'africa':path((0,62,-8,50),21,20)}
open(sys.argv[2],'w').write('Object.assign(MAPA,'+json.dumps(R)+');')
for k,v in R.items(): print(k,{n:len(s) for n,s in v.items()})
