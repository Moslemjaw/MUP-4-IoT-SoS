import html,sys,cairosvg
esc=html.escape; STY={'Synchronous','Asynchronous','Streaming'}; W0,H0=236,92
P=lambda kind,system,owner:dict(kind=kind,system=system,owner=owner)
CAT={'Crime Prevention Cloud':P('Cloud','Crime Prevention','Crime prevention agency'),'Police Cloud':P('Cloud','Police','Police authority'),
'Traffic Cloud':P('Cloud','Intelligent Traffic','City traffic authority'),'Traffic Fog':P('Fog','Intelligent Traffic','City traffic authority'),
'Ambulance Cloud':P('Cloud','Ambulance','Ambulance authority'),'Home Gateway Fog':P('Fog','Remote Patient Monitoring','Home-care provider'),
'Hospital Cloud':P('Cloud','Hospital','Hospital operator'),'Pharmacy Cloud':P('Cloud','Pharmacy','Pharmacy operator')}
SV={'Crime Detection':(300,600,'Crime Prevention Cloud'),'Protection Service':(100,200,'Police Cloud'),'Traffic Information Service':(200,400,'Traffic Cloud'),
'Fast Route Information':(150,300,'Traffic Cloud'),'Parking Space Information':(150,300,'Traffic Cloud'),'Transport Information':(250,500,'Traffic Cloud'),
'Smartphone Safety':(200,400,'Crime Prevention Cloud'),'Traffic Signal Control':(180,350,'Traffic Fog'),'Emergency Service':(100,200,'Ambulance Cloud'),
'Parking Space Information Interface':(50,100,'Traffic Cloud'),'Transport Information Interface':(50,100,'Traffic Cloud'),'Smartphone Safety Interface':(50,100,'Crime Prevention Cloud'),
'Vital Signs Collection':(50,100,'Home Gateway Fog'),'Deterioration Detection':(100,200,'Home Gateway Fog'),'Clinician Interface':(50,100,'Hospital Cloud'),
'Alert Confirmation':(100,200,'Hospital Cloud'),'Bed Management':(150,300,'Hospital Cloud'),'Care Handover':(100,200,'Hospital Cloud'),
'Patient Record':(200,400,'Hospital Cloud'),'Medication History':(200,400,'Pharmacy Cloud')}
S,A,T='Synchronous','Asynchronous','Streaming'; R='HTTP/REST'
# link: consumer(Required), provider(Provided), style, protocol, points consumer->provider, segment index for the symbol, label (x,y,anchor)
M={}
M['Figure 6 corrected Crime Prevention']=dict(W=1280,H=760,pk=['Crime Prevention Cloud','Police Cloud','Traffic Cloud'],
 sv={'Crime Detection':(340,300),'Protection Service':(740,300),'Traffic Information Service':(600,480),'Fast Route Information':(940,480)},
 comp=('Crime Prevention',290,196,930,500,['Crime Detection','Protection Service','Traffic Information Service','Fast Route Information']),
 parts=[('Choreographer','Crime Choreographer',340,612),('Fault Handler','Crime Fault Handler',600,612)],
 dv={'Roadside Camera':(30,318,150)},dl=[('Roadside Camera','Crime Detection',[(180,346),(340,346)],'images',(235,338,'middle'))],
 ln=[('Crime Detection','Protection Service',S,R,[(576,346),(740,346)],0,(658,330,'middle')),
 ('Protection Service','Traffic Information Service',S,R,[(790,392),(790,480)],0,(776,440,'end')),
 ('Protection Service','Fast Route Information',S,R,[(920,392),(920,430),(1058,430),(1058,480)],1,(989,414,'middle'))])
M['Figure 7 corrected Multiple Scenarios']=dict(W=1460,H=740,pk=['Traffic Cloud','Crime Prevention Cloud','Police Cloud','Ambulance Cloud','Traffic Fog'],
 sv={'Parking Space Information Interface':(30,210),'Transport Information Interface':(300,210),'Smartphone Safety Interface':(570,210),'Parking Space Information':(30,390),'Transport Information':(300,390),'Smartphone Safety':(570,390),'Protection Service':(920,390),'Emergency Service':(1194,390),'Traffic Signal Control':(920,570)},
 comp=None,parts=[],dv={'Police Car Unit':(963,228,150),'Ambulance Unit':(1237,228,150),'Roadside Unit':(600,588,150)},
 dl=[('Police Car Unit','Protection Service',[(1038,284),(1038,390)],'location',(1048,342,'start')),('Ambulance Unit','Emergency Service',[(1312,284),(1312,390)],'location',(1322,342,'start')),('Roadside Unit','Traffic Signal Control',[(750,616),(920,616)],'signal state',(835,608,'middle'))],
 ln=[('Parking Space Information Interface','Parking Space Information',S,R,[(148,302),(148,390)],0,(166,350,'start')),('Transport Information Interface','Transport Information',S,R,[(418,302),(418,390)],0,(436,350,'start')),('Smartphone Safety Interface','Smartphone Safety',S,R,[(688,302),(688,390)],0,(706,350,'start')),
 ('Smartphone Safety','Protection Service',S,R,[(806,436),(920,436)],0,(863,404,'m2')),('Protection Service','Traffic Signal Control',S,R,[(1038,482),(1038,570)],0,(1024,530,'end')),
 ('Emergency Service','Traffic Signal Control',S,R,[(1312,482),(1312,616),(1156,616)],1,(1234,598,'middle'))])
M['Figure 8 corrected Lane Conflict']=dict(W=1200,H=900,pk=['Police Cloud','Ambulance Cloud','Traffic Fog'],
 sv={'Protection Service':(80,290),'Emergency Service':(80,440),'Traffic Signal Control':(520,365)},
 comp=('Lane Coordination',40,196,1120,640,['Protection Service','Emergency Service','Traffic Signal Control']),
 parts=[('Choreographer','Lane Choreographer',880,290),('Emergent Behavior Analyzer','Lane Conflict Analyzer',880,440),('Fault Handler','Lane Fault Handler',520,520)],
 dep=[((990,346),(990,440),'delegates conflicts',(980,398,'end'))],dv={},dl=[],
 ln=[('Protection Service','Traffic Signal Control',S,R,[(316,336),(440,336),(440,392),(520,392)],0,(394,318,'middle')),('Emergency Service','Traffic Signal Control',S,R,[(316,486),(440,486),(440,430),(520,430)],0,(394,512,'middle'))],
 table=(80,630,[200,220,190,350],['Police request','Ambulance request','Lane condition','Decision'],[['Close lane','Open lane','Safe for ambulance','Ambulance passes, then the lane closes'],['Close lane','Open lane','Unsafe for ambulance','Lane closes, ambulance is rerouted'],['Close lane','None','Any','Lane closes'],['None','Open lane','Any','Lane opens']]))
M['Figure 9 Healthcare Emergency Patient Response']=dict(W=1560,H=1000,pk=['Home Gateway Fog','Hospital Cloud','Pharmacy Cloud','Ambulance Cloud','Traffic Cloud','Traffic Fog'],
 sv={'Vital Signs Collection':(40,330),'Deterioration Detection':(40,490),'Clinician Interface':(40,690),'Bed Management':(400,320),'Emergency Service':(800,320),'Alert Confirmation':(400,490),'Care Handover':(800,490),'Medication History':(400,670),'Patient Record':(800,670),'Traffic Information Service':(1284,320),'Fast Route Information':(1284,470),'Traffic Signal Control':(1284,620)},
 comp=('Emergency Patient Response',352,206,768,690,['Alert Confirmation','Emergency Service','Bed Management','Care Handover','Patient Record','Medication History']),
 parts=[('Choreographer','Response Choreographer',364,806),('Fault Handler','Response Fault Handler',594,806),('Emergent Behavior Analyzer','Response Conflict Analyzer',824,806)],
 dv={'Wearable':(40,214,112),'Ambulance Monitor':(162,214,150),'Road Sensors':(1327,214,150)},
 dl=[('Wearable','Vital Signs Collection',[(96,270),(96,330)],'vitals',(88,304,'end')),('Ambulance Monitor','Vital Signs Collection',[(226,270),(226,330)],'vitals',(236,304,'start')),('Road Sensors','Traffic Information Service',[(1402,270),(1402,320)],'traffic',(1412,300,'start'))],
 ln=[('Deterioration Detection','Vital Signs Collection',T,'MQTT',[(158,490),(158,422)],0,(176,460,'start')),
 ('Alert Confirmation','Deterioration Detection',A,'MQTT',[(400,515),(276,515)],0,(314,484,'m2')),
 ('Clinician Interface','Alert Confirmation',S,R,[(276,736),(316,736),(316,560),(400,560)],1,(300,652,'end')),
 ('Alert Confirmation','Bed Management',S,R,[(518,490),(518,412)],0,(504,455,'end')),
 ('Alert Confirmation','Emergency Service',S,R,[(636,515),(718,515),(718,366),(800,366)],1,(704,445,'end')),
 ('Alert Confirmation','Care Handover',A,'AMQP',[(636,552),(800,552)],0,(718,574,'middle')),
 ('Care Handover','Patient Record',S,R,[(940,582),(940,670)],0,(956,630,'start')),
 ('Care Handover','Medication History',S,R,[(850,582),(850,626),(518,626),(518,670)],1,(684,610,'middle')),
 ('Care Handover','Vital Signs Collection',T,'MQTT',[(1036,536),(1080,536),(1080,930),(18,930),(18,376),(40,376)],2,(549,952,'middle')),
 ('Emergency Service','Traffic Information Service',S,R,[(1036,366),(1284,366)],0,(1216,348,'middle')),
 ('Emergency Service','Fast Route Information',S,R,[(1036,366),(1150,366),(1150,516),(1284,516)],2,(1217,498,'middle')),
 ('Emergency Service','Traffic Signal Control',S,R,[(1036,366),(1150,366),(1150,666),(1284,666)],2,(1217,648,'middle'))])
TABLE5={('Crime Detection','Protection Service'),('Smartphone Safety','Protection Service'),('Protection Service','Traffic Information Service'),('Protection Service','Fast Route Information'),('Protection Service','Traffic Signal Control'),('Emergency Service','Traffic Information Service'),('Emergency Service','Fast Route Information'),('Emergency Service','Traffic Signal Control'),('Parking Space Information Interface','Parking Space Information'),('Transport Information Interface','Transport Information'),('Smartphone Safety Interface','Smartphone Safety')}
def check(n,m):
    e=[];sv=m['sv'];c=m['comp']; used={SV[s][2] for s in sv}
    def rule(ok,msg):
        if not ok: e.append(msg)
    for s in sv:
        rt,wc,pr=SV[s]; rule(0<rt<=wc,f'{s}: timing'); rule(CAT[pr]['kind'] in('Cloud','Fog'),f'{s}: provider'); rule(any(s in l[:2] for l in m['ln']),f'{s}: no port')
    rule(used==set(m['pk']),f'providers drawn {set(m["pk"])^used}'); rule(all(CAT[p]['owner'] for p in m['pk']),'owner')
    for a,b,st,pr,*_ in m['ln']: rule(a in sv and b in sv and a!=b and st in STY and pr,f'link {a}->{b}')
    for d,s,*_ in m['dl']: rule(d in m['dv'] and s in sv,f'device link {d}')
    rule(all(any(d==x[0] for x in m['dl']) for d in m['dv']),'unlinked device')
    k=[p[0] for p in m['parts']]
    if c: rule(len(c[5])>=2 and set(c[5])<=set(sv),'members'); rule(k.count('Choreographer')==1 and k.count('Fault Handler')==1 and k.count('Emergent Behavior Analyzer')<=1,'parts')
    else: rule(not k,'parts without composite')
    if 'Healthcare' not in n: rule({l[:2] for l in m['ln']}<=TABLE5,'link not in Table 5')
    # geometry: link ends sit on their service borders
    for a,b,_,_,p,*_ in m['ln']:
        for s,q in((a,p[0]),(b,p[-1])):
            x,y=sv[s]; rule((q[0] in(x,x+W0) and y<=q[1]<=y+H0) or (q[1] in(y,y+H0) and x<=q[0]<=x+W0),f'end off {s}')
    return e
def draw(n,m):
    o=[]; ink='#111'
    def T_(x,y,t,a='middle',s=13,e=''): o.append(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" {e}>{esc(t)}</text>')
    def box(x,y,w,h,f='#fff'): o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" stroke="{ink}" stroke-width="1.3"/>')
    def icon(x,y): o.append(f'<g fill="#fff" stroke="{ink}"><rect x="{x}" y="{y}" width="14" height="16"/><rect x="{x-4}" y="{y+3}" width="8" height="4"/><rect x="{x-4}" y="{y+9}" width="8" height="4"/></g>')
    B='font-weight="bold"'
    for i,p in enumerate(m['pk']):
        c=CAT[p]; x=30+i*250; y=62; o.append(f'<rect x="{x}" y="{y-22}" width="90" height="22" fill="#fff" stroke="{ink}" stroke-width="1.3"/>'); T_(x+45,y-6,f'«{c["kind"]}»',s=14); box(x,y,232,104)
        T_(x+116,y+20,p,s=16,e=B); box(x+12,y+30,208,62); icon(x+202,y+33); T_(x+105,y+46,'«System»',s=13.5); T_(x+105 if len(c['system'])>20 else x+116,y+64,c['system'],s=14 if len(c['system'])>20 else 15,e=B); T_(x+116,y+83,'owner = '+c['owner'],s=13)
    if m['comp']:
        cn,x,y,w,h,mem=m['comp']; box(x,y,w,h,'#f3f6f8'); icon(x+w-28,y+10); T_(x+w/2,y+20,'«Composite Service»',s=15); T_(x+w/2,y+40,cn,s=18,e=B)
        T_(x+w/2,y+61,f'RT = {sum(SV[s][0] for s in mem)} ms, WCET = {sum(SV[s][1] for s in mem)} ms',s=15)
    for d,s,p,l,q in m['dl']:
        o.append(f'<polyline points="{" ".join(f"{a},{b}" for a,b in p)}" fill="none" stroke="{ink}" stroke-width="1.2"/>'); T_(q[0],q[1],l,q[2],15)
    for a,b,st,pr,p,k,q in m['ln']:
        o.append(f'<polyline points="{" ".join(f"{u},{v}" for u,v in p)}" fill="none" stroke="{ink}" stroke-width="1.2"/>')
        (x1,y1),(x2,y2)=p[k],p[k+1]
        if n.startswith('Figure 9') and (a,b)==('Emergency Service','Traffic Information Service'): x1=1150
        cx,cy=(x1+x2)/2,(y1+y2)/2; L=abs(x2-x1)+abs(y2-y1); dx,dy=(x2-x1)/L,(y2-y1)/L
        o.append(f'<line x1="{cx-dx*9}" y1="{cy-dy*9}" x2="{cx+dx*6}" y2="{cy+dy*6}" stroke="{"#f3f6f8" if m["comp"] and m["comp"][1]<cx<m["comp"][1]+m["comp"][3] and m["comp"][2]<cy<m["comp"][2]+m["comp"][4] else "#fff"}" stroke-width="3"/>')
        px,py=-dy,dx; r=10; ax,ay=cx+px*r,cy+py*r; bx,by=cx-px*r,cy-py*r
        o.append(f'<path d="M{ax},{ay} A{r},{r} 0 0 1 {bx},{by}" fill="none" stroke="{ink}" stroke-width="1.4"/><circle cx="{cx+dx*1}" cy="{cy+dy*1}" r="5.5" fill="#fff" stroke="{ink}" stroke-width="1.4"/>')
        lab={'Synchronous':'Sync','Asynchronous':'Async','Streaming':'Stream'}[st]+', '+pr.replace('HTTP/','')
        T_(q[0],q[1]+(-2 if q[2]=='m2' else 5 if q[2]!='middle' else 0),lab,'middle' if q[2]=='m2' else q[2],13.5 if q[2]=='m2' else 15)
    for s,(x,y) in m['sv'].items():
        rt,wc,pr=SV[s]; box(x,y,W0,H0); icon(x+W0-20,y+6); T_(x+W0/2,y+17,'«Simple Service»',s=14); T_(x+W0/2,y+36,s,s=12.5 if len(s)>30 else 14.5 if len(s)>24 else 16.5,e=B); o.append(f'<line x1="{x}" x2="{x+W0}" y1="{y+44}" y2="{y+44}" stroke="{ink}"/>')
        T_(x+9,y+62,f'RT = {rt} ms, WCET = {wc} ms','start',14.5); T_(x+9,y+82,f'provider = {pr}','start',13.5 if len(pr)>18 else 14.5)
    for a,b,_,_,p,*_ in m['ln']:
        for u,v in(p[0],p[-1]): o.append(f'<rect x="{u-5}" y="{v-5}" width="10" height="10" fill="#fff" stroke="{ink}" stroke-width="1.3"/>')
    for d,(x,y,w) in m['dv'].items(): box(x,y,w,56); T_(x+w/2,y+22,'«Device»',s=14); T_(x+w/2,y+42,d,s=15,e=B)
    for k,t,x,y in m['parts']: box(x,y,220,56,'#e6eef2'); T_(x+110,y+22,f'«{k}»',s=14); T_(x+110,y+42,t,s=15.5,e=B)
    for (x1,y1),(x2,y2),t,q in m.get('dep',[]): o.append(f'<path d="M{x1},{y1} L{x2},{y2} M{x2-6},{y2-11} L{x2},{y2} L{x2+6},{y2-11}" fill="none" stroke="{ink}" stroke-width="1.2"/>'); T_(q[0],q[1],t,q[2],15)
    if 'table' in m:
        x,y,ws,hd,rows=m['table']; T_(x,y-10,'Decision rules held by the Lane Conflict Analyzer','start',16,B)
        for i,r in enumerate([hd]+rows):
            cx=x
            for w,t in zip(ws,r): box(cx,y+i*32,w,32,'#e6eef2' if i==0 else '#fff'); T_(cx+10,y+i*32+21,t,'start',15 if len(t)<36 else 14.5,B if i==0 else ''); cx+=w
    T_(30,m['H']-14,'Each «Simple Service» also owns one «Fault Handler» (not drawn). Ball = Provided, socket = Required. RT = responseTime. Values are illustrative.','start',14.5,'fill="#444"')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{m["W"]}" height="{m["H"]}" viewBox="0 0 {m["W"]} {m["H"]}" font-family="Arial, Liberation Sans, sans-serif"><rect width="100%" height="100%" fill="#fff"/>'+''.join(o)+'</svg>'
bad=0
for n,m in M.items():
    e=check(n,m); bad+=len(e); print(n,'services',len(m['sv']),'links',len(m['ln']),'violations',e)
    s=draw(n,m); cairosvg.svg2png(bytestring=s.encode(),write_to=n[:8]+'.png',scale=2); open(n[:8]+'.svg','w').write(s)
h=M['Figure 9 Healthcare Emergency Patient Response']; print('reused',[s for s in h['sv'] if s in('Emergency Service','Traffic Information Service','Fast Route Information','Traffic Signal Control')])
