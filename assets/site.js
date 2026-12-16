/* Digiwork site script. Edit CONFIG to switch features on. */
const CONFIG={
 email:"query@digiwork.online",
 whatsapp:"971523787903",      // international format, digits only, e.g. "923001234567". Empty = no WhatsApp button.
 calendly:"https://calendly.com/query-digiwork/30min",      // e.g. "https://calendly.com/digiwork/15min". Empty = booking buttons go to the contact page.
 ga4:"G-5XXWYBC40Q",           // e.g. "G-XXXXXXXXXX". Empty = no Google Analytics.
 metaPixel:"",       // e.g. "123456789012345". Empty = no Meta pixel.
 web3formsKey:"f41b9970-cf64-4e04-beb6-42fc974b6282"     // access key from web3forms.com. Empty = forms fall back to FormSubmit.
};
{
const ASSETS=new URL('.',document.currentScript.src).href, ROOT=new URL('..',ASSETS).href;
const href=p=>ROOT+p+(p.endsWith('/')&&window.DW_INDEX?'index.html':'');
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const still=matchMedia('(prefers-reduced-motion: reduce)').matches, fine=matchMedia('(pointer: fine)').matches;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* ---------- tracking ---------- */
window.dataLayer=window.dataLayer||[];
const track=(name,params={})=>{try{window.dataLayer.push({event:name,...params});if(window.gtag)gtag('event',name,params);if(window.fbq&&name==='generate_lead')fbq('track','Lead')}catch(e){}};
if(CONFIG.ga4&&!window.gtag){const s=document.createElement('script');s.async=1;s.src='https://www.googletagmanager.com/gtag/js?id='+CONFIG.ga4;document.head.appendChild(s);window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',CONFIG.ga4)}
if(CONFIG.metaPixel){!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init',CONFIG.metaPixel);fbq('track','PageView')}

/* ---------- booking + WhatsApp ---------- */
$$('[data-book]').forEach(a=>{
 if(CONFIG.calendly){a.href=CONFIG.calendly;a.target='_blank';a.rel='noopener'}
 a.addEventListener('click',()=>track('book_call_click',{location:a.dataset.book||'page'}));
});
if(CONFIG.whatsapp){
 const msg=encodeURIComponent('Hi Digiwork, I would like to know more about your services.');
 const w=$('#wa');if(w){w.href=`https://wa.me/${CONFIG.whatsapp}?text=${msg}`;w.classList.add('show')}
 $$('[data-wa]').forEach(a=>{a.href=`https://wa.me/${CONFIG.whatsapp}?text=${msg}`;a.hidden=false});$$('[data-wa-wrap]').forEach(w=>w.hidden=false);
}
document.addEventListener('click',e=>{const a=e.target.closest('a');if(!a)return;
 if(a.href.includes('wa.me'))track('whatsapp_click');
 else if(a.href.startsWith('mailto:'))track('email_click');});

/* ---------- glyphs ---------- */
const G={
 chat:'<path d="M4 5h16v11H9l-5 4z"/>',film:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M10 9l5 3-5 3z"/>',
 user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 phone:'<path d="M5 4h4l2 5-3 2a11 11 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 6a2 2 0 0 1 2-2z"/>',mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 doc:'<path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7"/>',globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
 bolt:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',ai:'<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
 db:'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',bell:'<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 21h4"/>',
 search:'<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5"/>',cart:'<path d="M3 4h2l2.5 11h11L21 7H6.5"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',chart:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',send:'<path d="M22 2L11 13M22 2l-7 20-4-9-9-4z"/>',
 hand:'<path d="M8 13V5a2 2 0 0 1 4 0v6M12 11V4a2 2 0 0 1 4 0v7M16 11V6a2 2 0 0 1 4 0v8a8 8 0 0 1-8 8h-1a7 7 0 0 1-6-3.5L3 15a2 2 0 0 1 3.4-2z"/>',
 heart:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',tooth:'<path d="M7 3c-2 0-3 2-3 4 0 3 1 5 2 8s1 6 3 6 2-4 3-4 1 4 3 4 2-3 3-6 2-5 2-8c0-2-1-4-3-4s-3 1-5 1-3-1-5-1z"/>',
 cup:'<path d="M4 8h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 9h2a2 2 0 0 1 0 4h-2M8 2v3M12 2v3"/>',home:'<path d="M3 11l9-7 9 7v9H3z"/><path d="M9 20v-6h6v6"/>',
 car:'<path d="M5 17h14v-5l-2-5H7l-2 5z"/><circle cx="8" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>',plane:'<path d="M21 16l-8-4V5a1.5 1.5 0 0 0-3 0v7l-8 4v2l8-2v3l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-3l8 2z"/>',
 bag:'<path d="M5 8h14l-1 13H6z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',bed:'<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="2"/>',
 scale:'<path d="M12 3v18M7 21h10M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/>',cap:'<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 code:'<path d="M8 8l-4 4 4 4M16 8l4 4-4 4M14 5l-4 14"/>',factory:'<path d="M3 21V10l6 4v-4l6 4V5h4l2 16z"/>',
 truck:'<path d="M2 6h12v10H2zM14 10h4l3 3v3h-7"/><circle cx="6" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',hammer:'<path d="M14 5l5 5-3 3-5-5zM11 8l-8 8 3 3 8-8"/>',
 brief:'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12h18"/>',calc:'<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h.01M12 12h.01M16 12h.01M8 16h.01M12 16h.01M16 16h.01"/>',
 mega:'<path d="M3 10v4h3l6 4V6L6 10zM16 9a4 4 0 0 1 0 6M19 6a8 8 0 0 1 0 12"/>',dumbbell:'<path d="M6 7v10M3 9v6M18 7v10M21 9v6M6 12h12"/>',
 scissors:'<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M8.5 8L20 18M8.5 16L20 6"/>',lock:'<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
 cloud:'<path d="M7 18a5 5 0 1 1 1-9.9A6 6 0 0 1 19 10a4 4 0 0 1 0 8z"/>',
 flow:'<circle cx="5" cy="12" r="3"/><circle cx="19" cy="6" r="3"/><circle cx="19" cy="18" r="3"/><path d="M8 12h4l4-5M12 12l4 5"/>'
};
const ico=k=>k.startsWith('app:')?`<span class="ic app"><img src="${ASSETS}icons/${k.slice(4)}.svg" alt="" width="22" height="22"></span>`:`<span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">${G[k]||G.bolt}</svg></span>`;
$$('[data-g]').forEach(el=>{el.innerHTML=`<svg viewBox="0 0 24 24" aria-hidden="true">${G[el.dataset.g]||G.bolt}</svg>`});

/* ---------- header, progress, menu ---------- */
const hdr=$('header.top'),prog=$('#prog'),links=$$('nav.main>a[href*="#"]:not(.btn)');
const onScroll=()=>{const y=scrollY,h=document.documentElement.scrollHeight-innerHeight;
 hdr&&hdr.classList.toggle('scrolled',y>10);if(prog)prog.style.transform=`scaleX(${h>0?Math.min(y/h,1):0})`;};
addEventListener('scroll',onScroll,{passive:true});onScroll();
const mb=$('#menuBtn'),mn=$('#mnav');
if(mb&&mn){const set=o=>{mn.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?'Close menu':'Open menu')};
 mb.addEventListener('click',()=>set(!mn.classList.contains('open')));mn.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>set(false)));
 addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})}
$$('.dd').forEach(d=>{const b=d.querySelector('button');let t;
 const set=o=>{d.classList.toggle('open',o);b.setAttribute('aria-expanded',o)};
 b.addEventListener('click',()=>set(!d.classList.contains('open')));
 if(fine){d.addEventListener('mouseenter',()=>{clearTimeout(t);set(true)});d.addEventListener('mouseleave',()=>{t=setTimeout(()=>set(false),180)})}
 d.addEventListener('keydown',e=>{if(e.key==='Escape'){set(false);b.focus()}});
 document.addEventListener('click',e=>{if(!d.contains(e.target))set(false)})});

/* ---------- headline words rise ---------- */
$$('.split').forEach(h=>{if(still)return;let i=0;
 const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3){const parts=c.textContent.split(/(\s+)/);const fr=document.createDocumentFragment();
   parts.forEach(p=>{if(!p)return;if(/^\s+$/.test(p)){fr.appendChild(document.createTextNode(' '));return}
    const w=document.createElement('span');w.className='w';w.setAttribute('aria-hidden','true');const s=document.createElement('span');s.style.setProperty('--i',i++);s.textContent=p;w.appendChild(s);fr.appendChild(w)});
   c.replaceWith(fr)}else if(c.nodeType===1&&c.tagName!=='BR'){const fr=document.createDocumentFragment();c.textContent.split(/\s+/).filter(Boolean).forEach((p,j)=>{if(j)fr.appendChild(document.createTextNode(' '));const w=document.createElement('span');w.className='w';w.setAttribute('aria-hidden','true');const s=document.createElement('span');s.style.setProperty('--i',i++);const e=document.createElement(c.tagName);e.textContent=p;s.appendChild(e);w.appendChild(s);fr.appendChild(w)});c.replaceWith(fr)}})};
 h.setAttribute('aria-label',h.textContent.trim());walk(h)});

/* ---------- scroll reveal ---------- */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
$$('.rv').forEach(el=>io.observe(el));

/* ---------- live task feed ---------- */
const feed=$('#feed');
if(feed){const T=[
 ['app:whatsapp','Website chat answered a price question','AI chat assistant'],['app:n8n','n8n agent qualified a new lead','Sales lead agent'],
 ['app:instagram','Reel edited and scheduled for 7pm','Content creation'],['app:gcal','Appointment booked for Thursday','Booking agent'],
 ['phone','Missed call followed up on WhatsApp','AI voice receptionist'],['app:gmail','Follow-up email sent to 12 prospects','Outreach agent'],
 ['app:stripe','Invoice sent and payment received','Invoice agent'],['app:gsheets','Weekly sales report sent to owner','Reporting agent']];
 const cnt=$('#fCount');let k=0,done=37;
 const add=()=>{const t=T[k++%T.length];const li=document.createElement('li');
  li.innerHTML=`${ico(t[0])}<span><b></b><small></small></span><span class="done">Done</span>`;
  li.querySelector('b').textContent=t[1];li.querySelector('small').textContent=t[2];feed.prepend(li);
  while(feed.children.length>5)feed.lastElementChild.remove();if(cnt)cnt.textContent=++done};
 for(let i=0;i<5;i++)add();if(!still)setInterval(add,2400);
 const fb=feed.closest('.panel');
 if(fb&&fine&&!still){fb.addEventListener('mousemove',e=>{const r=fb.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;fb.style.transform=`perspective(900px) rotateY(${x*5}deg) rotateX(${-y*5}deg)`});fb.addEventListener('mouseleave',()=>fb.style.transform='')}
}

/* ---------- services filter ---------- */
const tabs=$('#tabs'),grid=$('#grid');
if(tabs&&grid&&window.DW_SERVICES){const {cats,items}=window.DW_SERVICES;
 const show=k=>{[...tabs.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k));
  grid.innerHTML=items.filter(p=>!k||p.c===k).map((p,i)=>`<a class="card prod svc${p.hot?' hot':''}" style="--i:${i}" href="${href(p.u)}"><span class="top">${ico(p.i||'bolt')}<span class="cat">${esc(cats[p.c])}</span></span><h3>${esc(p.t)}</h3><p>${esc(p.d)}</p><ul class="ticks">${p.l.map(x=>`<li>${esc(x)}</li>`).join('')}</ul><span class="apps">${(p.a||[]).map(a=>`<img src="${ASSETS}icons/${a}.svg" alt="" width="30" height="30">`).join('')}</span><span class="more">Learn more <span class="ar">→</span></span></a>`).join('')};
 tabs.innerHTML=cats.map((c,i)=>`<button type="button">${esc(c)}<b>${i?items.filter(p=>p.c===i).length:items.length}</b></button>`).join('');
 [...tabs.children].forEach((b,i)=>b.addEventListener('click',()=>show(i)));
 const want=cats.findIndex(c=>c.toLowerCase().replace(/[^a-z0-9]+/g,'-')===location.hash.slice(1));show(want>0?want:0)}

/* ---------- n8n agent flows ---------- */
const AGENTS=[
 {n:"Sales lead agent",i:"user",d:"Every new lead gets qualified and answered in seconds. The agent asks the right questions, scores the lead, adds it to your CRM and alerts you only when a lead is ready to buy.",apps:["whatsapp:WhatsApp","meta:Meta lead ads","hubspot:HubSpot","gsheets:Google Sheets","gmail:Gmail"],
  s:[["bolt","t","New lead arrives","Form, WhatsApp or ad"],["ai","a","Qualifies the lead","Need, budget and timing"],["app:hubspot","x","Adds to your CRM","With score and notes"],["app:whatsapp","x","Sends a personal reply","WhatsApp or email"],["bell","x","Alerts you on hot leads","Straight to your phone"]]},
 {n:"Customer support agent",i:"chat",d:"Answers customer questions from your own help docs, solves the simple ones, and passes anything tricky to a person with the full conversation attached.",apps:["whatsapp:WhatsApp","gmail:Gmail","notion:Notion","slack:Slack","zendesk:Zendesk"],
  s:[["bolt","t","Customer message","Chat, email or DM"],["ai","a","Reads your knowledge base","Policies, prices, FAQs"],["chat","x","Answers or solves it","In your tone of voice"],["app:slack","x","Hands hard cases to a person","With full context"],["app:notion","x","Logs the ticket","For weekly review"]]},
 {n:"Booking agent",i:"cal",d:"Turns booking requests into confirmed appointments without back-and-forth, then sends reminders so fewer people miss their slot.",apps:["gcal:Google Calendar","calendly:Calendly","whatsapp:WhatsApp","twilio:Twilio SMS","gmail:Gmail"],
  s:[["bolt","t","Booking request","Chat, call or form"],["ai","a","Finds the best slot","Checks your calendar"],["app:gcal","x","Books the appointment","Adds to the calendar"],["app:whatsapp","x","Sends confirmation","With location and details"],["clock","x","Reminds before the visit","24 hours and 1 hour"]]},
 {n:"Outreach agent",i:"mail",d:"Finds prospects in your niche and city every day, researches each one, writes a personal email and follows up until they reply.",apps:["gmaps:Google Maps","gsheets:Google Sheets","openai:OpenAI","gmail:Gmail"],
  s:[["clock","t","Runs every morning","On a schedule"],["app:gmaps","x","Finds new prospects","By niche and city"],["ai","a","Writes a personal email","Based on their website"],["app:gmail","x","Sends and follows up","Stops when they reply"],["bell","x","Sends replies to your inbox","Marked by interest"]]},
 {n:"Content agent",i:"film",d:"Turns one line in a sheet into a script, caption and visuals, waits for your approval, then schedules the post.",apps:["gsheets:Google Sheets","openai:OpenAI","elevenlabs:ElevenLabs","instagram:Instagram","tiktok:TikTok"],
  s:[["app:gsheets","t","New idea in a sheet","One line is enough"],["ai","a","Writes script and caption","In your brand voice"],["app:elevenlabs","x","Creates voice and visuals","Ready to edit"],["hand","x","Asks for your approval","One tap to approve"],["app:instagram","x","Schedules the post","At the best time"]]},
 {n:"DM and comment agent",i:"phone",d:"Replies to Instagram and WhatsApp messages and comments instantly, shares the right link or price, and saves every new contact.",apps:["instagram:Instagram","whatsapp:WhatsApp","facebook:Facebook","gsheets:Google Sheets","hubspot:HubSpot"],
  s:[["app:instagram","t","New comment or DM","Instagram or WhatsApp"],["ai","a","Understands what they want","Price, info or booking"],["chat","x","Replies with the right answer","Link, price or next step"],["user","x","Captures the contact","Name and number"],["app:hubspot","x","Adds to your CRM","Tagged by interest"]]},
 {n:"Invoice and payments agent",i:"doc",d:"Creates invoices when a job is done, sends them, chases late payments politely and keeps your books sheet up to date.",apps:["stripe:Stripe","quickbooks:QuickBooks","xero:Xero","gmail:Gmail","gsheets:Google Sheets"],
  s:[["bolt","t","Job or order completed","From your CRM or store"],["app:stripe","x","Creates the invoice","With your branding"],["app:gmail","x","Sends it to the client","Email or WhatsApp"],["ai","a","Chases late payments","Polite, timed reminders"],["app:gsheets","x","Updates your books","Paid and unpaid"]]},
 {n:"Reporting agent",i:"chart",d:"Every week it pulls numbers from your apps, works out what changed and sends you a short, clear summary.",apps:["ga:Google Analytics","meta:Meta Ads","shopify:Shopify","gsheets:Google Sheets","slack:Slack"],
  s:[["clock","t","Every Monday at 9am","On a schedule"],["app:ga","x","Pulls data from your apps","Sales, ads and leads"],["ai","a","Explains what changed","In plain words"],["chart","x","Builds the report","Charts and key numbers"],["app:slack","x","Sends it to you","WhatsApp, email or Slack"]]},
 {n:"E-commerce order agent",i:"cart",d:"Handles each order from checkout to review: checks stock, updates the customer, books the courier and asks for a review after delivery.",apps:["shopify:Shopify","woocommerce:WooCommerce","whatsapp:WhatsApp","gsheets:Google Sheets"],
  s:[["app:shopify","t","New order placed","From your store"],["search","x","Checks stock","Flags low items"],["app:whatsapp","x","Updates the customer","Order and tracking"],["globe","x","Books the courier","Label and pickup"],["ai","a","Asks for a review","After delivery"]]},
 {n:"Hiring agent",i:"hand",d:"Reads every CV, scores it against the role, shortlists the best candidates and books their interviews.",apps:["gmail:Gmail","gdrive:Google Drive","linkedin:LinkedIn","gcal:Google Calendar","gsheets:Google Sheets"],
  s:[["app:gmail","t","New CV received","Email or form"],["ai","a","Scores against the role","Skills and experience"],["user","x","Shortlists candidates","With a short summary"],["app:gcal","x","Books interviews","Into your calendar"],["app:gsheets","x","Updates the hiring sheet","Every stage tracked"]]}
];
const picker=$('#picker'),flow=$('#flow');
if(picker&&flow){
 const only=picker.dataset.only?picker.dataset.only.split(',').map(Number):null;
 const list=only?only.map(i=>AGENTS[i]):AGENTS;
 let ag=0,step=-1,timer;const kinds={t:"Trigger",a:"AI agent",x:"Action"};
 picker.innerHTML=list.map(a=>`<button type="button">${ico(a.i)}${esc(a.n)}</button>`).join('');
 const nodes=()=>[...flow.querySelectorAll('.node')],wires=()=>[...flow.querySelectorAll('.wire')];
 const draw=()=>{const a=list[ag];[...picker.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===ag));
  $('#aName').textContent=a.n;$('#aDesc').textContent=a.d;
  $('#aApps').innerHTML=a.apps.map(x=>{const[f,n]=x.split(':');return`<span class="chip"><img src="${ASSETS}icons/${f}.svg" alt="" width="20" height="20">${esc(n)}</span>`}).join('');
  flow.innerHTML=a.s.map((s,i)=>(i?'<div class="wire"></div>':'')+`<div class="node${s[1]==='a'?' ai':''}">${ico(s[0])}<span class="k">${kinds[s[1]]}</span><h4>${esc(s[2])}</h4><small>${esc(s[3])}</small><span class="tick">✓ Done</span></div>`).join('');step=-1};
 const run=$('#aRun');
 const advance=()=>{const N=nodes(),W=wires();step++;
  if(step>N.length){N.forEach(n=>n.classList.remove('done','now'));W.forEach(w=>w.classList.remove('go','lit'));step=0}
  if(step===N.length){N.forEach(n=>{n.classList.remove('now');n.classList.add('done')});run.textContent='Run complete ✓';return}
  run.textContent='Running step '+(step+1)+' of '+N.length;
  N.forEach((n,i)=>{n.classList.toggle('done',i<step);n.classList.toggle('now',i===step)});
  if(step>0){const w=W[step-1];w.classList.add('go');setTimeout(()=>{w.classList.remove('go');w.classList.add('lit')},300)}};
 const play=()=>{clearInterval(timer);draw();if(still){nodes().forEach(n=>n.classList.add('done'));wires().forEach(w=>w.classList.add('lit'));run.textContent='Fully automated';return}advance();timer=setInterval(advance,600)};
 [...picker.children].forEach((b,i)=>b.addEventListener('click',()=>{ag=i;play();b.scrollIntoView({block:'nearest',inline:'nearest',behavior:still?'auto':'smooth'})}));
 play();
}

/* ---------- reel phone mock ---------- */
const pr=$('#pRows');
if(pr){const rows=["Hook written","Script ready","Voiceover added","Edit and captions","Music and sound","Cover and caption","Scheduled"];
 const labels=["01 · Idea","02 · Script","03 · Edit","04 · Ready"],prog2=$('#pProg'),lab=$('#pLabel'),cap=$('#pCap');
 pr.innerHTML=rows.map(r=>`<div class="row"><span>${r}</span><s>Queued</s></div>`).join('');const R=[...pr.children];let k=0;
 const tick=()=>{const n=k%(rows.length+3);R.forEach((r,i)=>{r.classList.toggle('in',i<=n);const s=r.querySelector('s');const d=i<n;s.textContent=d?'Done':'Working';s.classList.toggle('ok',d)});
  const p=Math.min(n/rows.length,1);prog2.style.width=p*100+'%';lab.textContent=labels[Math.min(Math.floor(p*3.99),3)];cap.textContent=p>=1?'Ready to post':'In the edit';k++};
 if(still){k=rows.length;tick()}else{tick();setInterval(tick,1300)}}

/* ---------- CRM pipeline mock ---------- */
const pipe=$('#pipe');
if(pipe&&!still){const cols=[...pipe.querySelectorAll('.col')];let n=0;
 const names=[["Sara K.","Dental check-up","New"],["Omar R.","Villa viewing","Hot"],["Ayesha M.","Monthly reels","New"],["James T.","Website + chat","Hot"]];
 setInterval(()=>{const from=cols[n%2],to=cols[n%2+1];const card=from.querySelector('.lead');if(card){card.remove();card.classList.remove('move');void card.offsetWidth;card.classList.add('move');to.insertBefore(card,to.children[1]);
   if(to.children.length>4)to.lastElementChild.remove()}
  const nm=names[n%names.length];if(cols[0].querySelectorAll('.lead').length<2){const d=document.createElement('div');d.className='lead move';d.innerHTML=`<b>${nm[0]}</b><small>${nm[1]}</small><span class="tag">${nm[2]}</span>`;cols[0].appendChild(d)}n++},2200)}

/* ---------- chat typing mock ---------- */
$$('[data-chat]').forEach(box=>{const lines=JSON.parse(box.dataset.chat);if(still){box.innerHTML=lines.map(l=>`<div class="${l[0]}">${esc(l[1])}</div>`).join('');return}
 let i=0;const step=()=>{if(i>=lines.length){setTimeout(()=>{box.innerHTML='';i=0;step()},3500);return}const l=lines[i++];
  if(l[0]==='a'){const t=document.createElement('div');t.className='typing';t.innerHTML='<i></i><i></i><i></i>';box.appendChild(t);setTimeout(()=>{t.remove();const d=document.createElement('div');d.className='a';d.textContent=l[1];box.appendChild(d);setTimeout(step,1400)},900)}
  else{const d=document.createElement('div');d.className='q';d.textContent=l[1];box.appendChild(d);setTimeout(step,900)}};step()});

/* ---------- checklist ---------- */
const sn=$('#sentNote');if(sn&&/[?&]sent=1/.test(location.search)){sn.hidden=false;track('form_sent_view')}
const ck=$('#checklist');
if(ck){const boxes=[...ck.querySelectorAll('input[type=checkbox]')],KEY='dw-check';let saved=[];try{saved=JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){}
 boxes.forEach(b=>{b.checked=saved.includes(b.value)});
 const upd=()=>{const on=boxes.filter(b=>b.checked);$('#sNum').textContent=on.length;$('#sBar').style.width=(on.length/boxes.length*100)+'%';
  $('#sMsg').textContent=on.length===0?'Tick every task your team still does by hand.':on.length<6?'A few quick wins. One automation could cover most of these.':on.length<14?'Plenty to automate. Start with the task that eats the most hours.':'Your team is doing a lot of work an AI system could take over.';
  try{localStorage.setItem(KEY,JSON.stringify(on.map(b=>b.value)))}catch(e){}
  };
 boxes.forEach(b=>b.addEventListener('change',upd));upd();
 const rs=$('#sReset');if(rs)rs.addEventListener('click',()=>{boxes.forEach(b=>b.checked=false);upd()})}

/* ---------- audit prefill from checklist ---------- */
const at=$('#auditTasks');if(at&&!$('#checklist')){try{const l=JSON.parse(localStorage.getItem('dw-check')||'[]');if(l.length&&!at.value)at.value=l.join('\n')}catch(e){}}

/* ---------- forms: Web3Forms (fast, emails CONFIG.email) with FormSubmit as fallback ---------- */
$$('form[data-form]').forEach(f=>{
 const msg=f.querySelector('.fmsg'),btn=f.querySelector('button[type=submit]'),label=btn?btn.innerHTML:'';
 f.addEventListener('submit',async e=>{
  f.querySelectorAll('.field-err').forEach(x=>x.remove());let bad=null;
  f.querySelectorAll('[required]').forEach(el=>{const v=el.value.trim();let m='';
   if(!v)m='Please fill this in.';else if(el.type==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v))m='Please enter a valid email address.';
   if(m){const p=document.createElement('span');p.className='field-err';p.textContent=m;el.closest('label').appendChild(p);el.setAttribute('aria-invalid','true');bad=bad||el}else el.removeAttribute('aria-invalid')});
  const hp=f.querySelector('[name=_honey]');
  if(bad||(hp&&hp.value)){e.preventDefault();if(bad)bad.focus();return}
  track('generate_lead',{form:f.dataset.form});
  if(!CONFIG.web3formsKey){if(btn){btn.textContent='Sending…';btn.style.opacity='.7'}return}
  e.preventDefault();
  const d={};new FormData(f).forEach((v,k)=>{if(!k.startsWith('_')&&!['access_key','redirect'].includes(k)&&v)d[k]=v});
  const body={access_key:CONFIG.web3formsKey,subject:(f.dataset.form==='audit'?'Free AI audit request: ':'New enquiry: ')+(d.business||d.name||''),from_name:'Digiwork website',form:f.dataset.form,page:location.pathname,...d};
  if(d.email)body.replyto=d.email;
  btn.disabled=true;btn.textContent='Sending…';msg.className='fmsg';msg.textContent='';
  const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),15000);
  try{const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(body),signal:ctl.signal});
   const j=await r.json().catch(()=>({}));clearTimeout(t);
   if(!r.ok||!j.success)throw new Error((j.message||'failed')+' ('+r.status+')');
   msg.className='fmsg ok';msg.textContent='Sent! Thanks, we got your message.';
   setTimeout(()=>{location.href=href('resources/automation-checklist/')+'?sent=1'},700);
  }catch(err){clearTimeout(t);msg.className='fmsg err';msg.innerHTML=`That didn't go through. Please try again, or email us at <a href="mailto:${CONFIG.email}">${CONFIG.email}</a>.<br><small style="font-weight:400;opacity:.75">Reason: ${esc(err.name==='AbortError'?'timed out':err.message||'unknown')}</small>`;btn.disabled=false;btn.innerHTML=label}
 })});

/* ---------- cursor follower ---------- */
if(fine&&!still){const c=$('#cur'),r=$('#ring');if(c&&r){let mx=0,my=0,rx=0,ry=0;
 addEventListener('mousemove',e=>{mx=e.clientX;my=e.clientY;c.style.transform=`translate(${mx}px,${my}px)`;document.body.classList.add('cur-on')});
 document.addEventListener('mouseleave',()=>document.body.classList.remove('cur-on'));
 const loop=()=>{rx+=(mx-rx)*.18;ry+=(my-ry)*.18;r.style.transform=`translate(${rx}px,${ry}px)`;requestAnimationFrame(loop)};loop();
 document.addEventListener('mouseover',e=>r.classList.toggle('big',!!e.target.closest('a,button,summary,select,input,textarea,label')))}}

$$('[data-year]').forEach(e=>e.textContent=new Date().getFullYear());
}
