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
# Creator posts and portraits for the launched campaign, from this repo's own images
IMG = os.path.join(ROOT, 'src-assets', 'img')
def put(src, dst, box=None, size=900, square=False):
    im = Image.open(os.path.join(IMG, src)).convert('RGB')
    if square:
        w, h = im.size; d = min(w, h); im = im.crop(((w - d) // 2, 0, (w - d) // 2 + d, d))
    if box: im = im.crop(box)
    im.thumbnail((size, size)); im.save(os.path.join(app, 'img', dst), quality=78, optimize=True, progressive=True)
put('brands-ugc2-1.png', 'ugc-bite.jpg')                          # creator biting a burger
put('brands-ugc2-5.png', 'ugc-sundae.jpg')                        # creator with a sundae
put('brands-ugc2-4.png', 'ugc-home.jpg')                          # creator cooking at home
put('brand-start-3.png', 'ugc-wrap.jpg', box=(0, 0, 1080, 760))   # Patty Pop burger in its wrapper
for i, f in enumerate(['hero-2.png', '6776e340.png', 'hero-1.png', 'hero-3.png', '2fb456f2.png', '5d1cbb31.png',
                       'de2be4e7.jpg', 'a14a7902.png', 'hero-4.png', 'fbd016fc.jpg'], 1):
    put(f, f'cr{i}.jpg', size=160, square=True)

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
sub("const CR_MAP='https://polysocial.cc/creator-map/celeste';", "const CR_MAP='/creator-map/celeste';")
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
Object.assign(A,{ppBite:'img/ppBite.jpg',ppBiteWide:'img/ppBiteWide.jpg',ppMeal:'img/ppMeal.jpg',ppLogo:'img/pattypop.png',pfAvatar:'img/pattypop.png'});
(()=>{const base=C.pickme;
const mk=(id,o)=>{C[id]=Object.assign({},base,{logo:'ppLogo',abbr:'PP',cat:'Food',brand:'Patty Pop',status:'active',access:'open',fee:'performance',
  platforms:['insta','tiktok'],visibility:'Patty Pop packaging must be clearly visible',
  ctas:['Grab yours at any Patty Pop in Colombo.','Order Patty Pop on PickMe Food and taste it for yourself.'],
  brandDesc:'Smash burgers, spicy wings and combo meals across Colombo.'},o);};
mk('ppwings',{img:'ppBiteWide',title:'Crispy Pop Chicken — Feel the crunch',time:'3 d ago',right:'12 d left',progress:47,joined:'186 joined',joinedShort:'186',
  money:'<span>Rs. 212,400 /</span><b>Rs. 450,000</b>',spent:'Rs. 212,400',available:'Rs. 237,600',budget:'Rs. 450,000',budgetN:450000,
  list:[['Base price per content','Rs. 3,500'],['Max earning per content','Rs. 60,000'],['Performance pricing','Rs. 1,500 / 1K views'],['Total budget','Rs. 450,000']],
  tags:[['Foodies','people'],['18-30 age','age'],['Colombo','pin'],['Reels','video']],
  reqDesc:'Film your first crunch of the Crispy Pop Chicken burger.'});
mk('ppsmash',{img:'ppMeal',title:'Patty Pop family weekend',time:'1 d ago',right:'20 d left',progress:18,joined:'64 joined',joinedShort:'64',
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
sub("const HOLD=30000;", "const HOLD=3500;")   # approve / reject undo window, shortened for the tour
sub("function postPaid(c,p){\n", "function postPaid(c,p){\n  if(c.fee==='flat') return c.rate;\n")
sub("const maxPaid=d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);",
    "const maxPaid=c.fee==='flat'?(d.approved.length?c.rate:0):d.approved.reduce((m,p)=>Math.max(m,Math.min(capPay,basePay+Math.round(p.views/1000*perfPay))),0);")
LAUNCH = r"""
/* Demo: the campaign the tour just requested, two weeks after it went live */
Object.assign(A,{ugcBite:'img/ugc-bite.jpg',ugcSundae:'img/ugc-sundae.jpg',ugcHome:'img/ugc-home.jpg',ugcWrap:'img/ugc-wrap.jpg'});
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
  const posts=['ugcBite','ugcWrap','ugcSundae',o.cover,'ugcHome','ppBite','ugcBite','ppBiteWide','ugcWrap','ugcSundae'];
  const kinds=['Reel','Post','Carousel'];
  A.ppCover=o.coverSrc;
  const approved=Array.from({length:o.approved},(_,i)=>{const p=CREW[(i*3)%8];
    return {...p,img:posts[i%posts.length],kind:kinds[i%3],platform:p.followers[i%2][0],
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
  SUB.ppnew={...CREW[8],posted:'12 min ago',media:{type:'reel',items:['ugcBite'],length:'0:28'},
    caption:'First bite of the new one at Patty Pop and the cheese pull did not disappoint 🍔🔥 Worth the queue. #PattyPop #ad'};
  MORE.ppnew=[
    {...CREW[3],posted:'1 hr ago',media:{type:'image',items:['ugcWrap']},caption:'Unwrapped, rated, finished in four bites. 9/10 from me. #PattyPop #ad'},
    {...CREW[4],posted:'3 hrs ago',media:{type:'reel',items:['ugcSundae'],length:'0:19'},caption:'Dessert first, burger second. Don’t judge me 🍦 #PattyPop #ad'},
    {...CREW[0],posted:'5 hrs ago',media:{type:'carousel',items:[o.cover,'ppBite']},caption:'Swipe for the tray, then the bite. Patty Pop with the girls 🍔 #PattyPop #ad'}];
  delete DASH.ppnew;const d=dash('ppnew');d.approved=approved;
  if(!EXPLORE.includes('ppnew')) EXPLORE.unshift('ppnew');
  /* Invite-only: the creators Patty Pop picked */
  INVITE.splice(0,INVITE.length,...CREW.map((p,i)=>({...p,campaigns:4+i*3,views:(120+i*310)*1e3,email:p.name.toLowerCase().replace(' ','.')+'@gmail.com',pending:i===9})));
  if(o.reviewed) d.pending=[];
  return c;
}
"""
sub("\nconst state={tab:'active'", LAUNCH + "\nconst state={tab:'active'")

# Fresh state on every load of the demo
sub("<script>\nfunction fallback(img){", "<script>\ntry{Object.keys(localStorage).filter(k=>k.startsWith('demo.pattypop')).forEach(k=>localStorage.removeItem(k));}catch(e){}\nfunction fallback(img){")
s = s.replace('</style>', 'html{scrollbar-gutter:auto;scrollbar-width:none;}html::-webkit-scrollbar{display:none;}\n</style>', 1)
s = s.replace('<title>', '<meta name="robots" content="noindex">\n<title>', 1)
open(os.path.join(app, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
