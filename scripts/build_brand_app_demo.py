"""Builds site/brand-app-demo/app/: a copy of the brand web app with a Patty Pop demo account.

The tour page (site/brand-app-demo/index.html) runs this copy in a browser-window frame and drives it.
Re-run after the brand web app changes:

    git clone https://github.com/ramithransika-srilanka/brand-web-app /tmp/brand-web-app
    python3 scripts/build_brand_app_demo.py /tmp/brand-web-app

Every patch below must still match the app's code; the script stops on the first one that doesn't.
"""
import shutil, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else '/home/user/ramithransika-srilanka/brand-web-app'
OUT = os.path.join(ROOT, 'site', 'brand-app-demo')
app = os.path.join(OUT, 'app')
shutil.rmtree(app, ignore_errors=True)
os.makedirs(os.path.join(app, 'img'))
shutil.copy(f'{SRC}/assets.js', app)
from PIL import Image  # pip install pillow
for f in ['pattypop.png', 'ppBite.jpg', 'ppBiteWide.jpg', 'ppMeal.jpg']:
    im = Image.open(f'{SRC}/campaign-screens/img/{f}')
    if f.endswith('.png'):
        im.thumbnail((160, 160)); im.save(os.path.join(app, 'img', f), optimize=True)
    else:
        im.thumbnail((1200, 1200)); im.convert('RGB').save(os.path.join(app, 'img', f), quality=80, optimize=True, progressive=True)
# Creator posts for the launched campaign: royalty-free photos from Pexels (src-assets/img/pexels, see CREDITS.md
# there), each used once. Vertical, 3:4. The first five are the submissions waiting for review.
PEX = os.path.join(ROOT, 'src-assets', 'img', 'pexels')
POSTS = [('6697280', .5), ('9211150', .5), ('14934053', .5), ('8202797', .5), ('31650392', .5),
         ('16482144', .5), ('4728889', .5), ('6697369', .5), ('12339107', .5), ('14836693', .5), ('20003221', .5),
         ('31228737', .5), ('31596401', .5), ('36863582', .5), ('4021958', .5), ('4115194', .5), ('4728877', .5),
         ('6941022', .5), ('6941023', .5), ('8467227', .5), ('8831740', .5), ('11135561', .5), ('27758760', .5),
         ('6697381', .5), ('5093847', .5), ('7801206', .42), ('5920758', .5), ('5920743', .62), ('3272281', .5)]
def vertical(src, dst, x=.5, size=(720, 960)):
    im = Image.open(src).convert('RGB'); w, h = im.size
    tw, th = (w, round(w * 4 / 3)) if h >= w * 4 / 3 else (round(h * 3 / 4), h)
    l = round((w - tw) * x); t = (h - th) // 2
    im = im.crop((l, t, l + tw, t + th)).resize(size, Image.LANCZOS)
    im.save(os.path.join(app, 'img', dst), quality=78, optimize=True, progressive=True)
for i, (pid, x) in enumerate(POSTS, 1):
    vertical(os.path.join(PEX, pid + '.jpg'), f'post{i}.jpg', x)
# Covers of Patty Pop's two other live campaigns (landscape)
for pid, dst in [('4061488', 'cover-chicken.jpg'), ('31650381', 'cover-family.jpg')]:
    im = Image.open(os.path.join(PEX, pid + '.jpg')).convert('RGB'); im.thumbnail((1200, 1200))
    im.save(os.path.join(app, 'img', dst), quality=78, optimize=True, progressive=True)
# Creator portraits: ten different people, royalty-free from Pexels (not the repo's photos of real creators).
# (photo id, face centre x, face centre y, square side as a share of the short edge)
FACES = [('18054916', .5, .3, .42), ('12926479', .55, .3, .5), ('15602468', .45, .22, .55), ('11297336', .53, .42, .62),
         ('18427477', .7, .32, .45), ('30109429', .53, .36, .45), ('1645820', .5, .42, .6), ('6723951', .5, .22, .45),
         ('2709388', .45, .4, .7), ('14570936', .5, .38, .8)]
for i, (pid, cx, cy, k) in enumerate(FACES, 1):
    im = Image.open(os.path.join(PEX, pid + '.jpg')).convert('RGB'); w, h = im.size; d = round(min(w, h) * k)
    l = min(max(0, round(w * cx - d / 2)), w - d); t = min(max(0, round(h * cy - d / 2)), h - d)
    im = im.crop((l, t, l + d, t + d)).resize((160, 160), Image.LANCZOS)
    im.save(os.path.join(app, 'img', f'cr{i}.jpg'), quality=80, optimize=True)

s = open(f'{SRC}/index.html', encoding='utf-8').read()

def sub(old, new, count=1):
    global s
    assert s.count(old) >= 1, old
    s = s.replace(old, new, count)

# Demo account: Patty Pop. Separate storage keys, reset on every load.
sub("const PROF_KEY='brand.profile';", "const PROF_KEY='demo.pattypop.profile';")
s = s.replace("'brand.campaignRequest'", "'demo.pattypop.campaignRequest'")
sub("name:'Uber Sri Lanka',category:'Mobility',website:'uber.com/lk'", "name:'Patty Pop',category:'Food',website:'pattypop.lk'")
sub("about:'Rides, Moto and deliveries across Colombo. We work with local creators to show how Uber fits into everyday city life.'",
    "about:'Smash burgers, spicy wings and combo meals across Colombo. Real people, real bites.'")
sub("owner:'Ashan Silva',email:'ashan.silva@uber.lk'", "owner:'Nimesha Perera',email:'nimesha@pattypop.lk'")
sub("logo:null,", "logo:'img/pattypop.png',")
sub("bankHolder:'Uber Lanka (Pvt) Ltd'", "bankHolder:'Patty Pop (Pvt) Ltd'")
s = s.replace('@uber.lk', '@pattypop.lk')
sub("socials:{insta:{handle:'@ubersrilanka',followers:10000},tiktok:{handle:'@uber.srilanka',followers:2500},linkedin:{handle:'Uber Sri Lanka',followers:546}}",
    "socials:{insta:{handle:'@pattypop.lk',followers:18400},tiktok:{handle:'@pattypop',followers:9600},linkedin:{handle:'Patty Pop',followers:820}}")

sub("ref:'PS-UBER-2041'", "ref:'PS-PATTY-2041'")

# The creator map is served by this same site.
sub("const CR_MAP='https://polysocial.cc/creator-map/celeste';", "const CR_MAP='/creator-map/pickme';")   # a Colombo map
# Demo only (not in the real app yet): invite-only campaigns can pay a performance fee as well as a flat fee.
sub("base:'',per1k:'',max:'',total:'',fee:'',count:''", "base:'',per1k:'',max:'',total:'',fee:'',count:'',pay:'flat'")
sub("const crTotal=()=>CR.access==='open'?num(CR.total):num(CR.fee)*num(CR.count);", "const crPerf=()=>CR.access==='open'||CR.pay==='performance';\nconst crTotal=()=>crPerf()?num(CR.total):num(CR.fee)*num(CR.count);")
sub("const open=CR.access==='open', money=", "const open=crPerf(), money=")
sub("return crHead('Budget')+\n    `<section class=\"dcard\"><h2>Campaign budget</h2>",
    "const rp=(v,t,d,ic)=>`<button type=\"button\" role=\"radio\" aria-checked=\"${CR.pay===v}\" data-cr=\"pick\" data-f=\"pay\" data-v=\"${v}\"><span class=\"rd\"></span><span><b>${ic}${t}</b><small>${d}</small></span></button>`;\n  return crHead('Budget')+(CR.access==='invite'?`<section class=\"dcard\"><h2>How creators are paid</h2><div class=\"cr-rc\" role=\"radiogroup\">${rp('flat','Flat fee','A fixed price for every post you approve.',FIXEDIC)}${rp('performance','Performance fee','A base price plus pay for every 1,000 views.',PERFIC)}</div></section>`:'')+\n    `<section class=\"dcard\"><h2>Campaign budget</h2>")
sub("crBar('#/create/'+(open?'details':'creators'),", "crBar('#/create/'+(CR.access==='open'?'details':'creators'),")

sub("const d=crDesign(), t=crTotal(), open=CR.access==='open', w=crWeeks();", "const d=crDesign(), t=crTotal(), open=crPerf(), w=crWeeks();")
# Patty Pop's campaigns replace the PickMe one.
PP = r"""
/* Demo account: Patty Pop campaigns */
Object.assign(A,{ppBite:'img/ppBite.jpg',ppBiteWide:'img/ppBiteWide.jpg',ppMeal:'img/ppMeal.jpg',ppReqCover:'img/ppMeal.jpg',ppLogo:'img/pattypop.png',pfAvatar:'img/pattypop.png',ppChicken:'img/cover-chicken.jpg',ppFamily:'img/cover-family.jpg'});
(()=>{const base=C.pickme;
const mk=(id,o)=>{C[id]=Object.assign({},base,{logo:'ppLogo',abbr:'PP',cat:'Food',brand:'Patty Pop',status:'active',access:'open',fee:'performance',
  platforms:['insta','tiktok'],visibility:'Patty Pop packaging must be clearly visible',
  ctas:['Grab yours at any Patty Pop in Colombo.','Order Patty Pop on PickMe Food and taste it for yourself.'],
  brandDesc:'Smash burgers, spicy wings and combo meals across Colombo.'},o);};
mk('ppwings',{img:'ppChicken',title:'Crispy Pop Chicken — Feel the crunch',time:'3 d ago',right:'12 d left',progress:47,joined:'186 joined',joinedShort:'186',
  money:'<span>Rs. 212,400 /</span><b>Rs. 450,000</b>',spent:'Rs. 212,400',available:'Rs. 237,600',budget:'Rs. 450,000',budgetN:450000,
  list:[['Base price per content','Rs. 3,500'],['Max earning per content','Rs. 60,000'],['Performance pricing','Rs. 1,500 / 1K views'],['Total budget','Rs. 450,000']],
  tags:[['Foodies','people'],['18-30 age','age'],['Colombo','pin'],['Reels','video']],
  reqDesc:'Film your first crunch of the Crispy Pop Chicken burger.'});
mk('ppsmash',{img:'ppFamily',title:'Patty Pop family weekend',time:'1 d ago',right:'20 d left',progress:18,joined:'64 joined',joinedShort:'64',
  money:'<span>Rs. 54,000 /</span><b>Rs. 300,000</b>',spent:'Rs. 54,000',available:'Rs. 246,000',budget:'Rs. 300,000',budgetN:300000,
  list:[['Base price per content','Rs. 3,000'],['Max earning per content','Rs. 50,000'],['Performance pricing','Rs. 1,500 / 1K views'],['Total budget','Rs. 300,000']],
  tags:[['Foodies','people'],['18-35 age','age'],['Colombo','pin'],['Reels','video']],
  reqDesc:'Bring the family to Patty Pop on the weekend and film the table.'});
EXPLORE.splice(0,EXPLORE.length,'ppwings','ppsmash');
notifications.forEach(n=>{n.brand='Patty Pop';n.detail&&(n.detail='Crispy Pop Chicken campaign');n.logo='ppLogo';});
})();
"""
sub("\nconst state={tab:'active'", PP + "\nconst state={tab:'active'")

# The tour's later stages: the request goes live as a Patty Pop campaign. It's go-live day: live since 9 AM.
sub("const HOLD=30000;", "const HOLD=12000;")   # approve / reject undo window, shortened for the tour (Next ends it)
sub("function postPaid(c,p){\n", "function postPaid(c,p){\n  if(c.fee==='flat') return c.rate;\n")
sub("const maxPaid=d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);",
    "const maxPaid=c.fee==='flat'?(d.approved.length?c.rate:0):d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);")
LAUNCH = r"""
/* Demo: the campaign the tour just requested, on the day it goes live (live since 9 AM, it's now late afternoon) */
for(let i=1;i<=29;i++) A['post'+i]='img/post'+i+'.jpg';
const CREW=[
  ['Nethmi Perera','@nethmi.eats',[['insta','31K'],['tiktok','14.2K']],'Food writer turned creator. Reviews Colombo’s takeaway spots so you don’t have to gamble on dinner.','Micro'],
  ['Dilan Fernando','@dilan.bites',[['tiktok','41K'],['insta','9.8K']],'Fast-food reviewer with zero chill. Big bites, honest scores, Colombo and suburbs.','Micro'],
  ['Sachini Wickramasinghe','@sachini.w',[['insta','26.5K'],['tiktok','9.2K']],'Lifestyle creator sharing friends-and-food moments, unboxings and weekend plans.','Micro'],
  ['Kavindu Jayasuriya','@kavindu.eats',[['tiktok','22K'],['insta','18.7K']],'Rating every new burger in Sri Lanka, one bite at a time.','Micro'],
  ['Tharushi Gunawardena','@tharu.g',[['insta','8.4K'],['tiktok','5.1K']],'Uni student sharing budget eats and study-day snacks.','Nano'],
  ['Isuru Bandara','@isuru.b',[['tiktok','27K'],['insta','11K']],'Road trips, hidden spots and a lot of food stops.','Micro'],
  ['Hiruni Dissanayake','@hiruni.d',[['insta','35K'],['tiktok','12K']],'Home cook and takeaway taster. Quick recipes and honest reviews.','Micro'],
  ['Pasindu Herath','@pasindu.h',[['tiktok','6.9K'],['insta','3.2K']],'Gym, meal prep and the odd cheat meal.','Nano'],
  ['Shenali Hewage','@shenali.h_',[['insta','118K'],['tiktok','46K']],'Colombo food and lifestyle. If it’s new and tasty, I’ve tried it.','Mid'],
  ['Chamodi Rajapaksha','@chamodi.r',[['insta','52K'],['tiktok','18K']],'Weekend plans, beach days and where to eat after.','Micro']
].map(([name,handle,followers,bio,tier],i)=>{A['cr'+(i+1)]='img/cr'+(i+1)+'.jpg';return {name,handle,followers,bio,tier,av:'cr'+(i+1)};});
function demoLaunch(o){
  const flat=o.fee==='flat', r=rng('pattypop'+o.kind), RSN=n=>'Rs. '+Math.round(n).toLocaleString('en-US');
  /* Every post its own photo: post1-5 wait for review, post6 on are live */
  const posts=Array.from({length:24},(_,i)=>'post'+(i+6));
  const kinds=['Reel','Post','Carousel'];
  A.ppCover=o.coverSrc;
  const approved=Array.from({length:o.approved},(_,i)=>{const p=CREW[(i*3)%8];
    return {...p,img:posts[i],kind:kinds[i%3],platform:(o.plats||['insta'])[i%(o.plats||['insta']).length],
      views:Math.round(600+r()*r()*9000),eng:+(3.5+r()*5.5).toFixed(1),posted:i?`${Math.min(7,1+Math.floor(i/2))} hr${i>1?'s':''} ago`:'40 min ago'};});
  const c={...C.ppwings,id:'ppnew',img:'ppCover',title:o.title,access:o.access,fee:o.fee,status:'active',today:true,time:'Live today',right:'21 d left',
    joined:o.joined+' joined',joinedShort:String(o.joined),tags:o.tags||C.ppwings.tags,reqDesc:o.brief};
  if(flat){Object.assign(c,{rate:o.rate,slots:o.count,filled:o.approved,
      list:[['Flat fee per content',RSN(o.rate)],['Slots',String(o.count)],['Slots filled',String(o.approved)],['Total budget',RSN(o.rate*o.count)]],budgetN:o.rate*o.count});}
  else c.list=[['Base price per content',RSN(o.base)],['Max earning per content',RSN(o.max)],['Performance pricing',RSN(o.per1k)+' / 1K views'],['Total budget',RSN(o.total)]],c.budgetN=o.total;
  C.ppnew=c;
  /* Spent so far: what the posts live today have earned */
  const spent=approved.reduce((a,p)=>a+postPaid(c,p),0);
  Object.assign(c,{spent:RSN(spent),available:RSN(c.budgetN-spent),budget:RSN(c.budgetN),progress:Math.round(spent/c.budgetN*100),
    money:`<span>${RSN(spent)} /</span><b>${RSN(c.budgetN)}</b>`});
  /* Waiting for review: four posts from four creators */
  SUB.ppnew={...CREW[8],posted:'12 min ago',media:{type:'reel',items:['post1'],length:'0:28'},
    caption:'First bite of the new one at Patty Pop and the cheese pull did not disappoint 🍔🔥 Worth the queue. #PattyPop #ad'};
  MORE.ppnew=[
    {...CREW[3],posted:'1 hr ago',media:{type:'image',items:['post2']},caption:'Held it up to the sky because it deserves it. Stacked, crispy, unreal. #PattyPop #ad'},
    {...CREW[4],posted:'3 hrs ago',media:{type:'reel',items:['post3'],length:'0:19'},caption:'Shake in one hand, burger on the table. Perfect Saturday at Patty Pop 🍔🥤 #PattyPop #ad'},
    {...CREW[0],posted:'5 hrs ago',media:{type:'carousel',items:['post4','post5']},caption:'Swipe for the tray, then the bite. Patty Pop with the girls 🍔 #PattyPop #ad'}];
  delete DASH.ppnew;const d=dash('ppnew');d.approved=approved;
  /* One submission per creator, so no photo shows twice */
  d.pending=d.pending.filter(s=>s.part===1).map(s=>({...s,parts:1,other:undefined}));
  /* Messages from the campaign's own creators */
  d.threads[0].who=CREW[8];d.threads[1].who=CREW[5];d.threads[2].who=CREW[2];
  if(!EXPLORE.includes('ppnew')) EXPLORE.unshift('ppnew');
  /* Invite-only: the creators Patty Pop picked */
  INVITE.splice(0,INVITE.length,...CREW.map((p,i)=>({...p,campaigns:4+i*3,views:(120+i*310)*1e3,email:p.name.toLowerCase().replace(' ','.')+'@gmail.com',pending:i===9})));
  if(o.reviewed) d.pending=[];
  return c;
}
"""
sub("\nconst state={tab:'active'", LAUNCH + "\nconst state={tab:'active'")

# Demo: a confirmed request goes to the Polysocial team for approval first; once approved it goes live on its date.
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>'
sub("<div class=\"cr-done\"><span class=\"ok\">${OKIC}</span><h1>Scheduled to go live</h1>",
    "<div class=\"cr-done\">${CR.psOk?`<span class=\"ok\">${OKIC}</span><h1>Approved · scheduled to go live</h1><p class=\"cr-done-p\">Polysocial approved your campaign. It goes live on this date.</p>`"
    ":`<span class=\"ok wait\">" + CLOCK + "</span><h1>Waiting for Polysocial approval</h1><p class=\"cr-done-p\">The Polysocial team checks every campaign before it goes live, usually within one working day. Once approved, it goes live on this date.</p>`}")
s = s.replace('</style>', '.cr-done .ok.wait{background:var(--blue-500,#1548eb);}.cr-done-p{max-width:440px;font-size:15px;line-height:22px;color:#555;}\n</style>', 1)

# Demo: the request flow of the live brand app (not in brand-web-app yet). A sent request waits on a Requests page while
# Polysocial reads it, accepts it and builds the campaign; the brand then reviews the pending campaign, accepts the
# quotation and approves it, and it is scheduled to go live.
REQ = r"""
/* ================= Demo: campaign requests ================= */
const QREF='PS-Q-2026-028', CREF='PS-CMP-PATTY-2026-000076', JOINURL='https://creator.app.polysocial.cc/j/pP7vKq2WxZr9LmT4nB8sYc3HdF6gJu1EaQ5o';
const RQ_PILL={sent:['Sent to Polysocial','Polysocial is reading your brief','amber'],accepted:['Accepted · Polysocial is creating it','Polysocial is creating the campaign','blue'],
  ready:['Waiting for your approval','Review it · approve it, or ask for changes','blue'],scheduled:['Scheduled','Goes live on its start date','green']};
const rqRS=n=>'Rs. '+Math.round(n).toLocaleString('en-US');
const rqAgo=()=>{const m=Math.max(0,Math.round((Date.now()-(CR.reqAt||Date.now()))/6e4));return m<1?'just now':m<60?m+' min ago':Math.round(m/60)+' hrs ago';};
const rqStart=()=>new Date(CR.start+'T00:00').toLocaleDateString('en-US',{month:'long',day:'numeric'});
function rqSet(st,patch){Object.assign(CR,patch||{});CR.req=st;lastDash=null;if(st==='ready'||st==='scheduled') rqCampaign();crSave();
  const h=location.hash;if(h.startsWith('#/request')||h.startsWith('#/campaign/ppreq')) route();}
/* The campaign Polysocial builds from the request */
function rqCampaign(){
  const d=crDesign(), perf=crPerf(), t=crTotal(), sch=CR.req==='scheduled';
  A.ppReqCover=CR.files[0]?.src||A.ppMeal;
  C.ppreq=Object.assign({},C.ppwings,{id:'ppreq',img:'ppReqCover',title:CR.title||d.title,access:CR.access,fee:perf?'performance':'flat',
    status:sch?'upcoming':'pending',statusLabel:sch?'Scheduled':'Pending',time:sch?'Goes live on '+rqStart():'Sent '+rqAgo(),right:crWeeks()+' run',
    progress:0,joined:'0 joined',joinedShort:'0',spent:'Rs. 0',available:rqRS(t),budget:rqRS(t),budgetN:t,money:`<span>Rs. 0 /</span><b>${rqRS(t)}</b>`,
    list:perf?[['Base price per content',rqRS(num(CR.base))],['Max earning per content',rqRS(num(CR.max))],['Performance pricing',rqRS(num(CR.per1k))+' / 1K views'],['Total budget',rqRS(t)]]
             :[['Flat fee per content',rqRS(num(CR.fee))],['Slots',String(num(CR.count))],['Slots filled','0'],['Total budget',rqRS(t)]],
    tags:d.tags,reqDesc:d.brief,platforms:d.plats,visibility:d.visible,ctas:[d.hook.replace(/[“”]/g,''),d.cta],ref:CREF});
  DASH.ppreq={pending:[],approved:[],threads:[],thread:0,dismissed:new Set(),plats:{an:'all',eg:'all',cm:'views',cp:'all'}};
  if(!EXPLORE.includes('ppreq')) EXPLORE.push('ppreq');
}
function viewRequest(){
  if(!CR.req) return `<div class="cr rq">${crHead('Requests')}<section class="dcard">${empty('No requests yet','Request a campaign and it shows up here while Polysocial works on it.')}<div class="rq-row"><a class="btn btn-pri" href="#/create">Request to create a campaign</a></div></section></div>`;
  const d=crDesign(), st=CR.req, c=C.ppreq, built=st==='ready'||st==='scheduled', [pill,sub,tone]=RQ_PILL[st];
  const kv=rows=>`<dl class="rq-kv">${rows.map(([k,v])=>`<dt>${k}</dt><dd>${v}</dd>`).join('')}</dl>`;
  const note={
    sent:`<section class="dcard rq-note"><b>Polysocial has your request.</b><p>It reads the brief and creates the campaign · questions show below. You can take it back to change it until then.</p><div class="rq-row"><button class="btn btn-sec" type="button" data-rq="edit">Take back to edit</button></div></section>`,
    accepted:`<section class="dcard rq-note"><b>Polysocial accepted your request.</b><p>It builds the whole campaign from your brief · the design, the creators and the budget · and sends it to you to review in one go. Anything to add? Say so in the remarks below.</p></section>`,
    ready:`<section class="dcard rq-wait"><h2>Waiting for your approval</h2><p>Polysocial sent you <b>${esc(c?.title||'')}</b> with a budget of ${rqRS(crTotal())} (quotation ${QREF}). Review it, accept the quotation and approve it to go live on the campaign’s page · or ask for changes there, with a remark, and Polysocial makes them.</p><div class="rq-row"><a class="btn btn-pri" id="rq-open" href="#/campaign/ppreq/admin/news">Open the pending campaign</a></div></section>`,
    scheduled:`<section class="dcard rq-wait"><h2>Scheduled to go live</h2><p>You approved <b>${esc(c?.title||'')}</b>. It goes live on ${rqStart()} and creators can join from then.</p><div class="rq-row"><a class="btn btn-pri" href="#/campaign/ppreq/admin/news">Open the campaign</a></div></section>`}[st];
  const persona=d.tags.filter(t=>t[1]!=='video').map(t=>t[0]).join(' · ')||'Creators who fit the brief';
  return `<div class="cr rq">
    <section class="dcard rq-head"><div><h1>${built?esc(c.title):'Campaign request'}</h1><p>Sent ${rqAgo()} by ${esc(PROF.email)}${built?` · <span class="rq-ref">${CREF}</span>`:''}</p></div>
      <div class="rq-st"><span class="rq-pill ${tone}">${pill}</span><small>${sub}</small></div></section>
    ${note}
    <section class="dcard"><h2>Remarks from Polysocial</h2><p class="rq-mut">If Polysocial has a concern or needs something clarified, it shows here · you’ll get a notification too.</p>
      ${(CR.remarks||[]).map(m=>`<div class="rq-msg ${m.who}"><b>${m.who==='you'?'You':'Polysocial'}</b>${esc(m.text)}</div>`).join('')}
      <form class="rq-form" data-rq-form="1"><input id="rq-input" placeholder="Add a note for Polysocial" autocomplete="off" aria-label="Add a note for Polysocial"><button type="submit" aria-label="Send">${OKIC}</button></form></section>
    <section class="dcard"><h2>Basics</h2><p class="rq-brief">${esc(CR.brief)}</p>${kv([['Goes live',crDate(CR.start)+' '+crTime(CR.time)],['Ends',crDate(CR.end)]])}</section>
    <section class="dcard"><h2>Details &amp; creators</h2>${kv([['Platforms',d.plats.map(p=>PLATNAME[p]).join(', ')],['Creator persona',esc(persona)],['Creator tiers','Nano, Micro'],
      ['How creators join',{invite:'Only the creators you invite',link:'Join link · only creators who open the link or scan the QR code'}[CR.access]||'Open · any creator on Polysocial can join']])}</section>
  </div>`;
}
/* The pending campaign's What's new: the approval card */
function rqNews(){
  const c=C.ppreq, sch=CR.req==='scheduled', say=t=>`<div class="bub them">${t}</div>`;
  const card=sch?'':`<div class="bub them act rq-act"><b>Approve this campaign to launch it</b><span>Polysocial set it up for you. Look it over as a creator sees it, then approve it or ask for changes. Approving schedules it to go live on its start date${CR.access==='link'?'. Its join link and QR code are made the day it goes live':''}.</span>
    <div class="rq-btns">${CR.quoteOk?'<button class="wn-go" type="button" data-rq="approve">Approve campaign</button>':'<a class="wn-go" href="#/campaign/ppreq/admin/quote">Review quotation</a>'}<button class="rq-ghost" type="button" data-rq="changes"${CR.quoteOk?' disabled':''}>Request changes</button>
    <a class="rq-ghost" href="#/campaign/ppreq" data-cdrawer="ppreq">View as creator</a></div></div>`;
  return `<section class="dcard wn"><div class="wn-msgs" id="wn-msgs"><p class="wn-sess">Today</p>
    ${say(`Polysocial sent you quotation ${QREF} for ${esc(c.title)} · review and approve it <a class="rq-a" href="#/campaign/ppreq/admin/quote">Open</a>`)}
    ${say('No creators have joined yet.')}${say(`You’ve spent Rs. 0 of your ${c.budget} budget (0%).`)}
    ${sch?say(`Approved. It goes live on ${rqStart()}; until then it waits under Scheduled.`)+say('You’re all caught up. Nothing needs your attention right now.'):say('1 thing needs your attention.')+card}
  </div><form class="ib-form" id="wn-form"><input id="wn-input" placeholder="Ask Polysocial about this campaign…" autocomplete="off" aria-label="Message about this campaign"><button class="btn btn-pri" type="submit">Send</button></form></section>`;
}
function rqQuote(){
  const c=C.ppreq, t=crTotal(), perf=crPerf();
  const pay=perf?`${rqRS(num(CR.base))} per post, ${rqRS(num(CR.per1k))} per 1,000 views, up to ${rqRS(num(CR.max))} a post`:`${rqRS(num(CR.fee))} a post for ${num(CR.count)} creators`;
  return `<section class="dcard">${dhead('Quotation &amp; invoice','Polysocial’s quotation for this campaign. Accept it, then approve the campaign to go live.')}
    <div class="rq-qh"><div><small>Quotation</small><b>${QREF}</b></div><div><small>For</small><b>${esc(c.title)}</b></div><div><small>To</small><b>${esc(PROF.bankHolder||PROF.name)}</b></div></div>
    <table class="rq-tbl"><tr><th>Item</th><th>Amount</th></tr>
      <tr><td>Creator payouts<small>${pay} · paid only for content you approve</small></td><td>${rqRS(t)}</td></tr>
      <tr><td>Campaign design and management<small>The brief, script, creators and approvals, by Polysocial</small></td><td>Included</td></tr>
      <tr><td>Platform fee<small>None: Polysocial only takes a commission on creator payouts</small></td><td>Rs. 0</td></tr>
      <tr class="tot"><td>Total</td><td>${rqRS(t)}</td></tr></table>
    <p class="rq-mut">The budget is held from your brand budget when you approve the campaign and paid out only for content you approve. Whatever isn’t spent comes back to you. The invoice follows when the campaign ends.</p>
    <div class="rq-row" id="rq-qact">${CR.quoteOk?'<span class="rq-pill green">Quotation accepted</span>':'<button class="btn btn-pri" type="button" data-rq="quote-ok">Accept quotation</button><button class="btn btn-sec" type="button" data-rq="changes">Request changes</button>'}</div></section>`;
}
/* Join link campaigns: a QR code look-alike and the link creators join through */
function rqQR(){const n=25,r=rng('pattypop-join');let o='';
  const fin=(x,y)=>`<rect x="${x}" y="${y}" width="7" height="7" fill="#121212"/><rect x="${x+1}" y="${y+1}" width="5" height="5" fill="#fff"/><rect x="${x+2}" y="${y+2}" width="3" height="3" fill="#121212"/>`;
  const inF=(x,y)=>(x<8&&y<8)||(x>16&&y<8)||(x<8&&y>16);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++) if(!inF(x,y)&&r()<.48) o+=`<rect x="${x}" y="${y}" width="1" height="1" fill="#121212"/>`;
  return `<svg viewBox="-1 -1 27 27" shape-rendering="crispEdges" aria-label="QR code"><rect x="-1" y="-1" width="27" height="27" fill="#fff"/>${o}${fin(0,0)}${fin(18,0)}${fin(0,18)}</svg>`;}
function rqJoin(id){
  const c=C[id], n=+c.joinedShort||0;
  return `<section class="dcard rq-jl">${dhead('Join link','Put this link on your website, or show its QR code. Creators who open it sign up or log in to Polysocial and land on this campaign. Nobody else can see it.')}
    <div class="rq-join"><div class="rq-qr">${rqQR()}</div><div class="rq-jr">
      <div class="rq-lrow"><div class="rq-link">${JOINURL}</div><button class="btn btn-pri" type="button" data-act="copy" data-v="${JOINURL}" data-done="Join link copied">${COPYIC}Copy link</button></div>
      <div class="rq-row"><span class="rq-pill green">Link on</span><span class="rq-mut">${n?n+' creators joined.':'No creators have joined yet.'}</span></div>
      <div class="rq-row"><button class="btn btn-sec" type="button" data-act="soon">Download QR code</button><button class="btn btn-sec" type="button" data-act="soon">Turn off</button><button class="btn btn-sec" type="button" data-act="soon">Reset link</button></div></div></div></section>`;
}
function rqModal(){
  const c=C.ppreq, m=document.createElement('div');m.className='cr-scrim';m.id='rq-modal';
  m.innerHTML=`<div class="cr-modal rq-modal" role="dialog" aria-modal="true" aria-label="Go live"><div class="rq-mh">Go live · ${esc(c.title)}</div>
    <div class="rq-mb"><b>Before “${esc(c.title)}” goes live, please confirm:</b><ul>
      <li>It goes live for creators on its start date, ${rqStart()} · until then it waits under Scheduled and its budget is held.</li>
      <li>Creators are paid from your brand budget for the content you approve, on the campaign’s pay terms and budget.</li>
      <li>You’ve checked the campaign · its design, creators and budget · and it’s right.</li></ul>
      <label class="cr-ck"><input type="checkbox" id="rq-terms"><span>I accept the Polysocial Terms &amp; Conditions and the Campaign Owner terms for this campaign.</span></label></div>
    <div class="rq-row rq-mf"><button class="btn btn-sec" type="button" data-rq="modal-x">Cancel</button><button class="btn btn-pri" type="button" data-rq="schedule" id="rq-sched" disabled>Accept &amp; schedule</button></div></div>`;
  document.body.appendChild(m);
}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-rq]');if(!b) return;const a=b.dataset.rq;
  if(a==='edit'){CR.req=null;CR.sent=false;crSave();location.hash='#/create/basics';return;}
  if(a==='quote-ok'){CR.quoteOk=true;crSave();toast('Quotation accepted');location.hash='#/campaign/ppreq/admin/news';return;}
  if(a==='changes'){toast('Say what should change in the remarks · Polysocial makes it');return;}
  if(a==='approve'){rqModal();return;}
  if(a==='modal-x'){document.getElementById('rq-modal')?.remove();return;}
  if(a==='schedule'){if(!document.getElementById('rq-terms')?.checked) return;document.getElementById('rq-modal')?.remove();lastDash=null;rqSet('scheduled');toast('Scheduled to go live on '+rqStart());location.hash='#/campaign/ppreq/admin/news';return;}
});
document.addEventListener('change',e=>{if(e.target.id==='rq-terms'){const b=document.getElementById('rq-sched');if(b) b.disabled=!e.target.checked;}});
document.addEventListener('submit',e=>{const f=e.target.closest('[data-rq-form]');if(!f) return;e.preventDefault();
  const i=document.getElementById('rq-input'), v=i.value.trim();if(!v) return;(CR.remarks=CR.remarks||[]).push({who:'you',text:v});crSave();route();toast('Note sent to Polysocial');});
"""
sub("\n/* ================= Router =================", REQ + "\n/* ================= Router =================")
RQCSS = """
.rq .dcard h2{font-size:17px;font-weight:600;line-height:24px;margin-bottom:10px;}
.rq-head{display:flex;align-items:flex-start;justify-content:space-between;gap:16px;}
.rq-head h1{font-size:20px;font-weight:600;line-height:26px;letter-spacing:-.01em;}
.rq-head p,.rq-mut{font-size:13px;line-height:19px;color:var(--grey-600);}
.rq-ref{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12px;letter-spacing:.04em;}
.rq-st{display:flex;flex-direction:column;align-items:flex-end;gap:4px;text-align:right;}
.rq-st small{font-size:12px;color:var(--grey-600);}
.rq-pill{display:inline-flex;align-items:center;height:22px;padding:0 9px;border-radius:100px;font-size:12px;font-weight:600;white-space:nowrap;}
.rq-pill.amber{background:#fdf1d8;color:#9a5b00;}.rq-pill.blue{background:var(--blue-100);color:var(--blue-600);}.rq-pill.green{background:#e3f4ea;color:var(--good);}
.rq-note{border-left:3px solid var(--blue-500)!important;}
.rq-note b{display:block;font-size:15px;line-height:22px;}.rq-note p,.rq-wait p{margin-top:4px;font-size:14px;line-height:21px;color:var(--grey-700);}
.rq-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin-top:14px;}
.rq-form{display:flex;align-items:center;gap:8px;margin-top:12px;padding:4px 4px 4px 16px;border:1px solid var(--grey-300,#cfcfcf);border-radius:100px;}
.rq-form input{flex:1;border:0;outline:0;font:inherit;font-size:14px;height:36px;background:none;}
.rq-form button{width:34px;height:34px;border-radius:100px;display:grid;place-items:center;background:var(--grey-200,#e8e8e8);color:var(--grey-600);}
.rq-form button svg{width:16px;height:16px;}
.rq-msg{margin-top:10px;font-size:14px;line-height:20px;color:var(--grey-800);}.rq-msg b{display:block;font-size:12px;color:var(--grey-600);}
.rq-brief{font-size:15px;line-height:23px;color:var(--grey-800);}
.rq-kv{display:grid;grid-template-columns:180px 1fr;gap:10px 16px;margin-top:14px;font-size:14px;line-height:20px;}
.rq-kv dt{color:var(--grey-600);}.rq-kv dd{color:var(--grey-800);font-weight:500;}
.rq-act{max-width:440px;}
.rq-btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px;}.rq-btns .wn-go{margin-top:0;border:0;}
.rq-ghost{display:inline-flex;align-items:center;height:32px;padding:0 14px;border-radius:100px;border:1px solid var(--blue-500);color:var(--blue-500);font-size:13px;font-weight:600;background:#fff;}
.rq-ghost[disabled]{opacity:.45;cursor:default;}
.rq-a{color:inherit;font-weight:600;text-decoration:underline;}
.rq-qh{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:16px 0;padding:14px 16px;border-radius:12px;background:var(--page-bg);}
.rq-qh small{display:block;font-size:12px;color:var(--grey-600);}.rq-qh b{font-size:14px;font-weight:600;}
.rq-tbl{width:100%;border-collapse:collapse;font-size:14px;margin-bottom:12px;}
.rq-tbl th{text-align:left;font-size:12px;font-weight:600;color:var(--grey-600);padding:8px 0;border-bottom:1px solid var(--line);}
.rq-tbl th:last-child,.rq-tbl td:last-child{text-align:right;white-space:nowrap;}
.rq-tbl td{padding:12px 0;border-bottom:1px solid var(--line);vertical-align:top;font-weight:500;}
.rq-tbl td small{display:block;font-weight:400;font-size:12px;color:var(--grey-600);margin-top:2px;}
.rq-tbl tr.tot td{font-weight:700;font-size:15px;border-bottom:0;}
.rq-modal{padding:0!important;gap:0!important;width:min(420px,100%)!important;overflow:hidden;}
.rq-mh{padding:14px 18px;font-size:13px;font-weight:600;border-bottom:1px solid var(--line);}
.rq-mb{padding:18px;font-size:14px;line-height:20px;}.rq-mb ul{margin:10px 0 14px 18px;color:var(--grey-700);font-size:13px;}.rq-mb li+li{margin-top:6px;}
.rq-mf{justify-content:flex-end;margin:0;padding:0 18px 18px;}
.rq-join{display:flex;gap:20px;align-items:center;margin-top:12px;}
.rq-qr{width:140px;height:140px;padding:8px;border:1px solid var(--line);border-radius:12px;flex:none;}.rq-qr svg{width:100%;height:100%;display:block;}
.rq-jr{flex:1;min-width:0;}
.rq-lrow{display:flex;gap:10px;align-items:center;}
.rq-link{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:14px;padding:10px 14px;border:1px solid var(--line);border-radius:10px;background:#fff;}
.rq-lrow .btn{flex:none;display:inline-flex;align-items:center;gap:6px;}.rq-lrow .btn svg{width:16px;height:16px;}
.rq-jr .rq-row{margin-top:12px;}
.rq-jl+.wn{margin-top:16px;}
.inv-joined{color:#1a7f37!important;}
"""
s = s.replace('</style>', RQCSS + '</style>', 1)

# Requests in the top menu and the router
sub("const items=[['campaigns','#/active',ICON.explore,'Campaigns'],", "const items=[['campaigns','#/active',ICON.explore,'Campaigns'],['requests','#/request',DOCIC,'Requests'],")
sub("  if(root==='create') return {root,id:null,admin:false,cstep:id||''};", "  if(root==='create') return {root,id:null,admin:false,cstep:id||''};\n  if(root==='request') return {root,id:null,admin:false};")
sub("  const create=!campaign&&root==='create';", "  const create=!campaign&&root==='create';\n  const req=!campaign&&root==='request';")
sub("if(!campaign&&!notifs&&!fin&&!prof&&!create) state.tab=", "if(!campaign&&!notifs&&!fin&&!prof&&!create&&!req) state.tab=")
sub("create?viewCreate(cstep):viewExplore();", "create?viewCreate(cstep):req?viewRequest():viewExplore();")
sub("document.body.classList.toggle('dash',admin||fin||prof||create);", "document.body.classList.toggle('dash',admin||fin||prof||create||req);")
sub("document.body.classList.toggle('explore',!campaign&&!notifs&&!fin&&!prof&&!create);", "document.body.classList.toggle('explore',!campaign&&!notifs&&!fin&&!prof&&!create&&!req);")
sub("sb.hidden=campaign||notifs||fin||prof||create;", "sb.hidden=campaign||notifs||fin||prof||create||req;")
sub("if(campaign||notifs||fin||prof||create) sb.classList.remove('on');", "if(campaign||notifs||fin||prof||create||req) sb.classList.remove('on');")
sub("document.title=(create?'Request to create a campaign':", "document.title=(req?'Campaign request':create?'Request to create a campaign':")
sub("n.dataset.root===(fin?'financials':'campaigns')", "n.dataset.root===(fin?'financials':req||id==='ppreq'?'requests':'campaigns')")
# Sending the request lands on the Requests page (the design, budget and go-live steps are now Polysocial's)
sub("    Object.assign(CR,{sent:true,ready:Date.now()+1800,version:1,threads:{},pop:null,approved:false,creatorsOk:false,terms:false});crSave();location.hash='#/create/details';return;}",
    "    Object.assign(CR,{sent:true,req:'sent',reqAt:Date.now(),quoteOk:false,remarks:[]});crSave();location.hash='#/request';return;}")
sub("${CR.sent?'Update request':'Send request'}", "Send request")
sub("return `<div class=\"cr\">${crStepper(step)}${body}</div>`;", "return `<div class=\"cr\">${step==='basics'?'':crStepper(step)}${body}</div>`;")
sub("return crHead('What is the campaign about?')+", "return crHead('Request to create a campaign')+")
# The pending campaign: status label, its own sections, hidden from the lists until it is scheduled
sub("<span class=\"dsh-status ${c.status}\">${c.status}</span>", "<span class=\"dsh-status ${c.status}\">${c.statusLabel||c.status}</span>")
sub("const SECTIONS=[['news','What’s new'],", "const SECTIONS=[['quote','Quotation & invoice'],['news','What’s new'],")
sub("['creators','Creators'],", "['join','Join link'],['creators','Creators'],")
sub("const SECWHEN={", "const SECWHEN={quote:c=>c.id==='ppreq',join:c=>c.access==='link'&&c.status==='active',")
sub("function secNews(id){\n", "function secNews(id){\n  if(id==='ppreq') return rqNews();\n")
sub("const body={news:secNews,", "const body={quote:rqQuote,join:rqJoin,news:id=>(C[id].access==='link'&&C[id].status==='active'?rqJoin(id):'')+secNews(id),")
# The campaign tabs of the live app: Active, Pending action (waiting on the brand), Scheduled, Completed
sub('''  <a href="#/active" data-tab="active">Active</a>
  <a href="#/completed" data-tab="completed">Completed</a>
  <a href="#/upcoming" data-tab="upcoming">Upcoming</a>''', '''  <a href="#/active" data-tab="active">Active</a>
  <a href="#/pending" data-tab="pending">Pending action</a>
  <a href="#/upcoming" data-tab="upcoming">Scheduled</a>
  <a href="#/completed" data-tab="completed">Completed</a>''')
sub("const TABS={active:'Active campaigns',completed:'Completed campaigns',upcoming:'Upcoming campaigns'};",
    "const TABS={active:'Active campaigns',pending:'Pending action',upcoming:'Scheduled campaigns',completed:'Completed campaigns'};")
sub("<h2>No ${state.tab} campaigns yet</h2>", "<h2>No ${{upcoming:'scheduled'}[state.tab]||state.tab} campaigns yet</h2>")
sub("{active:'Campaigns that are live right now show up here.',", "{active:'Campaigns that are live right now show up here.',pending:'Campaigns Polysocial created for you wait here for your approval.',")

# A third way to join, as in the live app: a join link (with a QR code) that only those who open it can use
LINKIC = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4.5 4.5 0 006.4 0l3.2-3.2a4.5 4.5 0 00-6.4-6.4L11.8 5.8"/><path d="M14 10a4.5 4.5 0 00-6.4 0l-3.2 3.2a4.5 4.5 0 006.4 6.4l1.4-1.4"/></svg>'
sub("const ACCESS={open:'Open',invite:'Invite only'};", "const ACCESS={open:'Open',invite:'Invite only',link:'Link only'};\nconst LINKIC='" + LINKIC + "';")
sub("${c.access==='invite'?LOCK:UNLOCK}", "${c.access==='open'?UNLOCK:LOCK}", -1)
sub("${c.access==='invite'?'Invite only':'Open campaign'}", "${{invite:'Invite only',link:'Link only'}[c.access]||'Open campaign'}")
sub("<h2>Who can join? <span class=\"cr-req\">Required</span></h2>", "<h2>How can creators join? <span class=\"cr-req\">Required</span></h2>")
sub("${rc('access','invite','Invite only','Only creators you select.',LOCK)}",
    "${rc('access','invite','Invite only','Only creators you select.',LOCK)}${rc('access','link','Join link','Only creators who open the link or scan its QR code.',LINKIC)}")
sub("const crPerf=()=>CR.access==='open'||CR.pay==='performance';", "const crPerf=()=>CR.access!=='invite'||CR.pay==='performance';")
sub("const crDetailsOk=()=>CR.sent&&CR.approved&&(CR.access==='open'||CR.creatorsOk);", "const crDetailsOk=()=>CR.sent&&CR.approved&&(CR.access!=='invite'||CR.creatorsOk);")
sub("crBar('#/create/'+(CR.access==='open'?'details':'creators'),", "crBar('#/create/'+(CR.access!=='invite'?'details':'creators'),")

sub("creators:c=>c.access==='invite'||c.fee==='flat',", "creators:c=>c.access==='invite'||c.fee==='flat'||c.access==='link'&&c.status==='active',")
sub("    ${c.pending?`<div class=\"inv-pend\">", "    ${C[id].access==='link'?'<div class=\"inv-pend\"><span class=\"inv-joined\">Joined through the link</span></div>':c.pending?`<div class=\"inv-pend\">")

s = s.replace('</style>', '.cr-rc:has([data-f="access"]){grid-template-columns:repeat(3,minmax(0,1fr));}\n</style>', 1)

# Go-live day: What's new, analytics and the inbox speak of today, hour by hour
sub("${sess('Mon, 5 Oct · 10:12 AM',say(`${c.joinedShort} creators have joined this campaign so far.`)",
    "${sess(c.today?'Today · 9:00 AM':'Mon, 5 Oct · 10:12 AM',(c.today?say('Your campaign is live. Creators can see it and join from now.'):'')+say(`${c.joinedShort} creators have joined this campaign so far.`)")
sub("${sess('Yesterday · 4:05 PM',", "${sess(c.today?'Today · 1:20 PM':'Yesterday · 4:05 PM',")
sub("${sess('Today · 9:41 AM',", "${sess(c.today?'Today · 4:52 PM':'Today · 9:41 AM',")
sub("const c=C[id], ago=p=>p.posted==='Yesterday'?1:parseInt(p.posted)||0;",
    "const c=C[id], ago=p=>/hr|min|now/.test(p.posted)?-1:p.posted==='Yesterday'?1:parseInt(p.posted)||0;")
sub("const r=rng(id+m+plat), shape=Array.from({length:14},(_,i)=>.4+i/14+r()*.5)",
    "const hourly=!!C[id].today, NB=hourly?8:14;   /* live since 9 AM: one column an hour */\n  const r=rng(id+m+plat), shape=Array.from({length:NB},(_,i)=>.4+i/NB+r()*.5)")
sub("const head=dhead(title,sub);", "const head=C[id].today?dhead(title.replace('per day','per hour'),sub.replace('each day','each hour')):dhead(title,sub);")
sub("const today=new Date(), label=i=>{const t=new Date(today);t.setDate(t.getDate()-(13-i));return t.toLocaleDateString('en-GB',{day:'numeric',month:'short'});};",
    "const today=new Date(), label=hourly?i=>{const h=9+i;return (h>12?h-12:h)+(h<12?' AM':' PM');}:i=>{const t=new Date(today);t.setDate(t.getDate()-(13-i));return t.toLocaleDateString('en-GB',{day:'numeric',month:'short'});};")
sub("const pt=vals.map((v,i)=>[((i+.5)/14*100).toFixed(2),", "const pt=vals.map((v,i)=>[((i+.5)/NB*100).toFixed(2),")
sub("<path class=\"ar\" d=\"${line} L${pt[13][0]} 100", "<path class=\"ar\" d=\"${line} L${pt[NB-1][0]} 100")
sub("<div class=\"chart-col${i===13?' r':''}${i<3?' tl':i>10?' tr':''}\"", "<div class=\"chart-col${i===NB-1?' r':''}${i<3?' tl':i>NB-4?' tr':''}\"")
sub("<span>${label(0)}</span><span>${label(7)}</span><span>Today</span>", "<span>${label(0)}</span><span>${label(hourly?4:7)}</span><span>${hourly?'Now':'Today'}</span>")
sub("{who:others[2]||others[1],unread:false,time:'2 d',", "{who:others[2]||others[1],unread:false,time:C[id]?.today?'3 hrs':'2 d',")

# Go-live day: no week-on-week change yet, so the tiles say what period they cover
sub("<span class=\"d\">${views?'<span class=\"up\">▲ 32%</span> last 7 days':'N/A'}</span>",
    "<span class=\"d\">${views?(C[id].today?'Since 9 AM today':'<span class=\"up\">▲ 32%</span> last 7 days'):'N/A'}</span>")
sub("<span class=\"d\"><span class=\"up\">▲ ${pct(12,40)}%</span> last 7 days</span>", "<span class=\"d\">${C[id].today?'Since 9 AM today':`<span class=\"up\">▲ ${pct(12,40)}%</span> last 7 days`}</span>")
sub("<span class=\"d\"><span class=\"up\">▲ ${pct(8,30)}%</span> last 7 days</span>", "<span class=\"d\">${C[id].today?'Since 9 AM today':`<span class=\"up\">▲ ${pct(8,30)}%</span> last 7 days`}</span>")
sub("<span class=\"d\"><span class=\"up\">▲ ${(.2+r()*1.2).toFixed(1)} pts</span> last 7 days</span>", "<span class=\"d\">${C[id].today?'Since 9 AM today':`<span class=\"up\">▲ ${(.2+r()*1.2).toFixed(1)} pts</span> last 7 days`}</span>")
sub("<span class=\"d\">${delta()} last 7 days</span>", "<span class=\"d\">${C[id].today?'Since 9 AM today':delta()+' last 7 days'}</span>")

# Fresh state on every load of the demo
sub("<script>\nfunction fallback(img){", "<script>\ntry{Object.keys(localStorage).filter(k=>k.startsWith('demo.pattypop')).forEach(k=>localStorage.removeItem(k));}catch(e){}\nfunction fallback(img){")
s = s.replace('</style>', 'html{scrollbar-gutter:auto;scrollbar-width:none;}html::-webkit-scrollbar{display:none;}\n</style>', 1)
s = s.replace('<title>', '<meta name="robots" content="noindex">\n<title>', 1)
open(os.path.join(app, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
