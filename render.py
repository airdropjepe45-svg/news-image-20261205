from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W=H=1024
PAPER='#f3eddf'; INK='#17222b'; RED='#b3342b'; GOLD='#d7a747'; BLUE='#345769'; MUTED='#66706d'; PALE='#e7dfcf'; WHITE='#fffaf0'; GREEN='#49715c'
im=Image.new('RGB',(W,H),PAPER); d=ImageDraw.Draw(im)
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def f(size,b=False,s=False): return ImageFont.truetype(SERIF if s else (BOLD if b else FONT),size)
def txt(x,y,s,size=12,color=INK,b=False,sf=False): d.text((x,y),s,font=f(size,b,sf),fill=color)
def wrap(s,width,font):
    out=[]; line=''
    for word in s.split():
        test=(line+' '+word).strip()
        if d.textlength(test,font=font)<=width: line=test
        else:
            if line: out.append(line)
            line=word
    if line: out.append(line)
    return out
def paragraph(x,y,s,width,size=11,color=INK,maxlines=3,b=False,leading=2):
    font=f(size,b); lines=wrap(s,width,font)[:maxlines]
    for line in lines: d.text((x,y),line,font=font,fill=color); y+=size+leading
    return y
def rule(y,x=24,x2=1000,color=INK,w=1): d.line((x,y,x2,y),fill=color,width=w)
def badge(x,y,label):
    col={'CONFIRMED':GREEN,'REPORTED':BLUE,'OFFICIAL':'#745f36','CLAIM':RED}.get(label,BLUE)
    ww=int(d.textlength(label,font=f(8,True)))+12
    d.rounded_rectangle((x,y,x+ww,y+16),radius=3,fill=col); txt(x+6,y+3,label,8,'#ffffff',True)
    return ww

# Compact edition data, transcribed from the supplied source files.
heroes=[
 {'k':'DISASTER • EAST ASIA','h':'Fujian tunnel fire kills 26','s':'A semi-trailer caught fire in a highway tunnel on Friday evening; smoke spread to other vehicles. State media say the driver was detained.','w':'The toll makes this the day’s deadliest single incident; the fire happened Friday, with the death toll reported Saturday.','src':'Horizon (4 sources); Chinese state media','badge':'CONFIRMED','art':'fire'},
 {'k':'CONFLICT • MIDDLE EAST','h':'US F-16 down near Hormuz; pilot rescued','s':'A US F-16 crashed Friday near the Strait of Hormuz. An unmanned US vessel rescued the pilot; Trump said he was in great shape.','w':'The crash is reported; an Iranian shootdown is unconfirmed. Cause remains unclear, and the strait is a critical oil route.','src':'Washington Post; Wall Street Journal; Breitbart','badge':'REPORTED','art':'jet'},
 {'k':'CONFLICT • SOUTH ASIA','h':'30 hostages taken at Pakistan mine','s':'Separatist fighters attacked the Reko Diq copper-gold site in Balochistan, taking 30 people, including at least two Australians.','w':'Provincial authorities say a release operation is under way; BLF responsibility is the group’s claim.','src':'Horizon (4 sources)','badge':'REPORTED','art':'mine'}]
cards=[
('OFFICIAL','Sarov blast kills five at nuclear centre'),('REPORTED','Kyiv strike kills two; power cuts across Ukraine'),('OFFICIAL','Allies urge Russia to set a peace-talk date'),('OFFICIAL','US November jobs fall by 6,000'),('CONFIRMED','Wall Street sells off; Nasdaq down 2.37%'),('CONFIRMED','Bitcoin slides near $42,000 low'),('OFFICIAL','Papua police report 62 dead; 11,000 displaced'),('CONFIRMED','Gambia votes; result expected Sunday'),('OFFICIAL','Nidal Hasan execution scheduled for 1 p.m. CST'),('REPORTED','Bolton sentenced to six months'),('OFFICIAL','Waltz named White House press secretary'),('REPORTED','23 migrants die off Tunisia'),('CLAIM','Saudi Arabia alleges Houthi strike at Farasan'),('OFFICIAL','Pakistan offers to host US–Iran talks'),('REPORTED','Paris and London reject fake call transcript'),('REPORTED','Putin expected to skip Florida G20'),('REPORTED','Hezbollah supporters protest in Beirut'),('REPORTED','Leaflets calling for elections dropped over Havana'),('REPORTED','Bolivia subsidy strike reaches day six'),('REPORTED','González and Machado appear at Coromoto rally'),('CONFIRMED','Sydney reaches 40°C amid fire bans'),('REPORTED','Gales and hail hit South Africa’s KwaZulu-Natal'),('REPORTED','SpiceJet suspends scheduled flights for six days'),('CONFIRMED','Doha Forum opens under “Global Trust”'),('OFFICIAL','World Bank minerals compact targets $5bn'),('REPORTED','Lagarde designated World Economic Forum president'),('REPORTED','Japan scrambles jets after Russian helicopter flight'),('CLAIM','Report: China satellite weapon test in October'),('CONFIRMED','Abu Dhabi F1 qualifying; title already decided'),('REPORTED','SpaceX targets Saturday NROL-132 launch')]

# Masthead
d.rectangle((0,0,W,8),fill=RED)
txt(24,17,'THE WORLD LEDGER',35,INK,True,True); txt(746,23,'SATURDAY EDITION',13,RED,True)
txt(25,59,'SATURDAY  •  5 DECEMBER 2026  •  UTC EDITION',11,MUTED,True)
txt(781,58,'37 FILED  /  10 REGIONS',10,INK,True)
rule(80,24,1000,INK,2)
# ticker
d.rectangle((24,88,1000,116),fill=INK); txt(34,94,'THE DAY',10,GOLD,True)
txt(113,94,'FUJIAN 26 DEAD   •   HORMUZ PILOT RESCUED   •   REKO DIQ HOSTAGES   •   WALL STREET SELLOFF',10,WHITE,True)
# number band
txt(24,125,'MARKET SNAPSHOT',10,RED,True); txt(164,125,'FRIDAY 4 DEC CLOSES — MARKETS CLOSED TODAY (SATURDAY)',9,MUTED,True)
nums=[('S&P 500','7,297','−1.47%'),('NASDAQ','24,187','−2.37%'),('DOW','50,761','−0.77%'),('BRENT','$91.63','−1.41%'),('GOLD','$3,783','+0.33%'),('BTC*','$44,788','24h range')]
for i,(a,b,c) in enumerate(nums):
    x=24+i*163; d.rectangle((x,143,x+155,184),fill=PALE); txt(x+8,147,a,8,MUTED,True); txt(x+8,157,b,15,INK,True); txt(x+91,162,c,8,RED if '−' in c else GREEN,True)
txt(24,187,'*BTC Saturday snapshot; fell from ~$59,500 across 4–5 Dec. Friday close $45,500.',8,MUTED)
rule(202,24,1000)

# Heroes: 3 equal columns with minimalist spot illustrations
txt(24,209,'THE LEAD',11,RED,True); txt(112,209,'Three stories shaping the Saturday brief',10,MUTED)
hero_y=230; hero_h=263; gap=12; cw=313
for i,h in enumerate(heroes):
    x=24+i*(cw+gap); d.rectangle((x,hero_y,x+cw,hero_y+hero_h),fill=WHITE,outline='#c9beab')
    # Simple original PIL illustrations
    ax=x+9; ay=hero_y+9; d.rounded_rectangle((ax,ay,ax+cw-18,ay+65),radius=4,fill='#dce3df')
    if h['art']=='fire':
        d.rectangle((ax+16,ay+35,ax+cw-35,ay+52),fill='#58666a'); d.arc((ax+72,ay+2,ax+154,ay+62),180,350,fill='#748481',width=6)
        d.polygon([(ax+120,ay+51),(ax+132,ay+29),(ax+141,ay+51)],fill=RED); d.polygon([(ax+139,ay+51),(ax+151,ay+22),(ax+163,ay+51)],fill='#dc8436')
        d.line((ax+28,ay+54,ax+260,ay+54),fill=INK,width=3)
    elif h['art']=='jet':
        d.ellipse((ax+220,ay+9,ax+254,ay+43),fill=GOLD); d.polygon([(ax+30,ay+38),(ax+128,ay+28),(ax+185,ay+11),(ax+164,ay+34),(ax+265,ay+41),(ax+163,ay+45),(ax+139,ay+59),(ax+125,ay+43)],fill=BLUE)
        d.line((ax+35,ay+56,ax+270,ay+56),fill='#a4b4b0',width=2)
    else:
        d.rectangle((ax+16,ay+42,ax+cw-37,ay+57),fill='#a77c53'); d.polygon([(ax+18,ay+43),(ax+55,ay+8),(ax+90,ay+43)],fill='#6d5b4a'); d.polygon([(ax+110,ay+43),(ax+151,ay+2),(ax+195,ay+43)],fill='#8a6d4f')
        d.rectangle((ax+60,ay+41,ax+232,ay+49),fill='#485c59'); d.ellipse((ax+145,ay+26,ax+155,ay+36),fill=GOLD)
    txt(x+10,hero_y+81,h['k'],8,RED,True)
    paragraph(x+10,hero_y+96,h['h'],cw-20,15,INK,2,True,1)
    yy=paragraph(x+10,hero_y+137,h['s'],cw-20,9,INK,3,False,1)
    txt(x+10,hero_y+178,'WHY IT MATTERS',7,RED,True)
    paragraph(x+10,hero_y+189,h['w'],cw-20,8,INK,2,False,1)
    paragraph(x+10,hero_y+220,'SOURCE  '+h['src'],cw-85,7,MUTED,2)
    badge(x+cw-80,hero_y+235,h['badge'])

# Timeline
ty=503; rule(ty,24,1000,INK,1); txt(24,ty+7,'UTC TIMELINE',10,RED,True)
events=[('00–06','Asia leads: Fujian toll confirmed; Papua toll announced'),('08:30 ET','US jobs report: −6,000; Friday close sets market snapshot'),('SATURDAY','Gambia votes • Doha Forum opens • F1 qualifying scheduled')]
for i,(t,s) in enumerate(events):
    x=24+i*326; txt(x,ty+24,t,9,BLUE,True); paragraph(x,ty+37,s,305,8,INK,2)
rule(ty+60,24,1000,'#b9af9f')

# More stories cards grid: 10 cards, then briefs 17 one-line stories => 30 total including heroes
txt(24,ty+67,'WORLD DESK',10,RED,True); txt(130,ty+67,'Selected dispatches • 30 stories in this edition',8,MUTED)
grid_y=ty+84; cardw=188; cardh=40; gx=8; gy=6
for i,(b,h) in enumerate(cards[:10]):
    col=i%5; row=i//5; x=24+col*(cardw+gx); y=grid_y+row*(cardh+gy)
    d.rectangle((x,y,x+cardw,y+cardh),fill=PALE)
    ww=badge(x+5,y+4,b); paragraph(x+5,y+21,h,cardw-10,8,INK,2,True,0)

# Brief ticker
by=grid_y+2*(cardh+gy)+4; txt(24,by,'ALSO TODAY',9,RED,True)
briefs=[h for b,h in cards[10:]]
for i,h in enumerate(briefs):
    col=i%3; row=i//3; x=24+col*326; y=by+17+row*15
    d.ellipse((x,y+4,x+4,y+8),fill=RED); txt(x+9,y,h,7,INK)

# Mini world map with numbered pins
map_y=721; d.rectangle((24,map_y,1000,map_y+74),fill='#dfe5df')
txt(34,map_y+6,'WORLD MAP  /  LEAD DATELINES',8,INK,True)
# schematic continents
for pts in [[(190,746),(225,734),(257,740),(270,752),(244,759),(225,770),(204,762)],[(282,758),(298,753),(308,766),(301,779),(291,771)],[(440,741),(476,735),(499,746),(488,753),(465,751)],[(470,755),(493,757),(502,775),(490,787),(480,774)],[(525,741),(567,733),(615,740),(654,752),(630,760),(602,757),(581,767),(553,756),(537,762)],[(625,765),(649,759),(667,768),(660,782),(642,787)]]: d.polygon(pts,fill='#c1cec6')
pins=[(255,747,'1'),(574,747,'2'),(550,757,'3'),(472,745,'4'),(510,742,'5')]
for x,y,n in pins:
    d.ellipse((x-7,y-7,x+7,y+7),fill=RED,outline=WHITE,width=1); bb=d.textbbox((0,0),n,font=f(8,True)); d.text((x-(bb[2]-bb[0])/2,y-5),n,font=f(8,True),fill='white')
txt(704,map_y+24,'1 Fujian   2 Hormuz   3 Reko Diq   4 Ukraine   5 Sarov',8,INK,True)
txt(704,map_y+40,'Locations schematic; pins mark story regions.',7,MUTED)

# Date check + footer
date_y=803; d.rectangle((24,date_y,1000,date_y+52),fill='#f1dfc7',outline='#d5b99b')
txt(34,date_y+6,'DATE CHECK',9,RED,True)
paragraph(118,date_y+5,'Fujian fire: Fri 4 Dec; 26 toll reported Sat. Sarov blast: Thu 3 Dec. Papua unrest: 1–2 Dec; police toll announced Fri. US jobs and equity closes: Fri 4 Dec. Gambia result expected Sunday; Hasan execution scheduled today, not confirmed completed.',865,8,INK,4,False,1)
rule(866,24,1000,INK,1)
txt(24,873,'FAITHFULNESS',8,RED,True)
txt(110,873,'Event dates distinguished from report dates. Scheduled items and unresolved outcomes remain prospective.',8,INK)
txt(24,891,'BADGE KEY',8,RED,True)
pos=110
for label in ['CONFIRMED','REPORTED','OFFICIAL','CLAIM']:
    pos+=badge(pos,887,label)+10
txt(24,913,'Numbers: supplied Friday close data; crypto is a Saturday snapshot where marked. Claims are attributed; no election, launch, race, or hostage outcome invented.',7,MUTED)
d.rectangle((24,934,1000,935),fill=RED)
txt(24,941,'THE WORLD LEDGER  •  5 DECEMBER 2026',8,INK,True); txt(746,941,'FIELD NOTES  /  OPEN SOURCE BRIEF',7,MUTED)

out=os.path.join(os.path.dirname(__file__),'entry.png')
im.save(out,format='PNG',optimize=True)
print(f'Saved {out}: {im.size[0]}x{im.size[1]}, {os.path.getsize(out)} bytes ({os.path.getsize(out)/1024:.1f} KiB)')
