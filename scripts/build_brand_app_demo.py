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
mk('ppwings',{img:'ppBiteWide',title:'Spicy Pop Wings — Feel the heat',time:'3 d ago',right:'12 d left',progress:47,joined:'186 joined',joinedShort:'186',
  money:'<span>Rs. 212,400 /</span><b>Rs. 450,000</b>',spent:'Rs. 212,400',available:'Rs. 237,600',budget:'Rs. 450,000',budgetN:450000,
  list:[['Base price per content','Rs. 3,500'],['Max earning per content','Rs. 60,000'],['Performance pricing','Rs. 1,500 / 1K views'],['Total budget','Rs. 450,000']],
  tags:[['Foodies','people'],['18-30 age','age'],['Colombo','pin'],['Reels','video']],
  reqDesc:'Film your first bite of the Spicy Pop Wings and react honestly to the heat.'});
mk('ppsmash',{img:'ppMeal',title:'Double Smash launch week',time:'1 d ago',right:'20 d left',progress:18,joined:'64 joined',joinedShort:'64',
  money:'<span>Rs. 54,000 /</span><b>Rs. 300,000</b>',spent:'Rs. 54,000',available:'Rs. 246,000',budget:'Rs. 300,000',budgetN:300000,
  list:[['Base price per content','Rs. 3,000'],['Max earning per content','Rs. 50,000'],['Performance pricing','Rs. 1,500 / 1K views'],['Total budget','Rs. 300,000']],
  tags:[['Foodies','people'],['18-35 age','age'],['Colombo','pin'],['Reels','video']],
  reqDesc:'Show the new Double Smash from unwrap to last bite.'});
EXPLORE.splice(0,EXPLORE.length,'ppwings','ppsmash');
notifications.forEach(n=>{n.brand='Patty Pop';n.detail&&(n.detail='Spicy Pop Wings campaign');n.logo='ppLogo';});
})();
"""
sub("\nconst state={tab:'active'", PP + "\nconst state={tab:'active'")
# Fresh state on every load of the demo
sub("<script>\nfunction fallback(img){", "<script>\ntry{Object.keys(localStorage).filter(k=>k.startsWith('demo.pattypop')).forEach(k=>localStorage.removeItem(k));}catch(e){}\nfunction fallback(img){")
s = s.replace('</style>', 'html{scrollbar-gutter:auto;scrollbar-width:none;}html::-webkit-scrollbar{display:none;}\n</style>', 1)
s = s.replace('<title>', '<meta name="robots" content="noindex">\n<title>', 1)
open(os.path.join(app, 'index.html'), 'w', encoding='utf-8').write(s)
print('ok', len(s))
