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
Object.assign(A,{ppBite:'img/ppBite.jpg',ppBiteWide:'img/ppBiteWide.jpg',ppMeal:'img/ppMeal.jpg',ppLogo:'img/pattypop.png',pfAvatar:'img/pattypop.png',ppChicken:'img/cover-chicken.jpg',ppFamily:'img/cover-family.jpg'});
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

# The tour's later stages: the request goes live as a Patty Pop campaign, two weeks in.
sub("const HOLD=30000;", "const HOLD=12000;")   # approve / reject undo window, shortened for the tour (Next ends it)
sub("function postPaid(c,p){\n", "function postPaid(c,p){\n  if(c.fee==='flat') return c.rate;\n")
sub("const maxPaid=d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);",
    "const maxPaid=c.fee==='flat'?(d.approved.length?c.rate:0):d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);")
LAUNCH = r"""
/* Demo: the campaign the tour just requested, two weeks after it went live */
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
      views:Math.round(3000+r()*r()*60000),eng:+(3.5+r()*5.5).toFixed(1),posted:i?`${Math.min(13,1+Math.floor(i/2))} d ago`:'Yesterday'};});
  const c={...C.ppwings,id:'ppnew',img:'ppCover',title:o.title,access:o.access,fee:o.fee,status:'active',time:'14 d ago',right:'7 d left',
    joined:o.joined+' joined',joinedShort:String(o.joined),tags:o.tags||C.ppwings.tags,reqDesc:o.brief};
  if(flat){Object.assign(c,{rate:o.rate,slots:o.count,filled:o.approved,
      list:[['Flat fee per content',RSN(o.rate)],['Slots',String(o.count)],['Slots filled',String(o.approved)],['Total budget',RSN(o.rate*o.count)]],budgetN:o.rate*o.count});}
  else c.list=[['Base price per content',RSN(o.base)],['Max earning per content',RSN(o.max)],['Performance pricing',RSN(o.per1k)+' / 1K views'],['Total budget',RSN(o.total)]],c.budgetN=o.total;
  C.ppnew=c;
  /* Keep the spend near 70% of the budget: two weeks into three */
  let spent=approved.reduce((a,p)=>a+postPaid(c,p),0);
  for(let n=0;spent>c.budgetN*.72&&n<40;n++){approved.forEach(p=>p.views=Math.round(p.views*.9));spent=approved.reduce((a,p)=>a+postPaid(c,p),0);}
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

# Fresh state on every load of the demo
sub("<script>\nfunction fallback(img){", "<script>\ntry{Object.keys(localStorage).filter(k=>k.startsWith('demo.pattypop')).forEach(k=>localStorage.removeItem(k));}catch(e){}\nfunction fallback(img){")
s = s.replace('</style>', 'html{scrollbar-gutter:auto;scrollbar-width:none;}html::-webkit-scrollbar{display:none;}\n</style>', 1)
s = s.replace('<title>', '<meta name="robots" content="noindex">\n<title>', 1)
open(os.path.join(app, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
