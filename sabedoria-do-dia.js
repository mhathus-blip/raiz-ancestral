/* Sabedoria do Dia — protótipo isolado, sem depender de serviços externos. */
(() => {
'use strict';
const epoch=Date.UTC(2026,10,28);
const tips=[
['pet','Sustentabilidade','Transforme garrafas em vasos','Lave uma garrafa PET de bebida, corte com cuidado e faça furos de drenagem. Coloque substrato e plante uma muda pequena. Proteja as bordas.','garrafa;preparação;vaso'],
['aveia','Alimentação','Vitamina de banana e aveia','Bata uma banana, 200 ml de leite ou bebida vegetal e duas colheres de aveia. Sirva logo após o preparo.','ingredientes;preparo;vitamina'],
['tomate','Cultivo','Tomates: água no solo','Regue junto à base da planta, evitando molhar as folhas. Observe a umidade do solo antes de regar novamente.','muda;rega;tomate'],
['cha','Chás e infusões','Infusão de hortelã','Use folhas de hortelã culinária bem lavadas e água quente. Deixe em infusão por alguns minutos e coe. Não substitui tratamentos.','folhas;infusão;xícara'],
['composto','Compostagem','Transforme resíduos em composto','Combine restos vegetais com folhas secas, mantenha a mistura aerada e levemente úmida. Evite carnes e gorduras.','resíduos;mistura;composto'],
['almoco','Mini receita','Almoço simples e colorido','Combine arroz, feijão e legumes cozidos com folhas lavadas. Varie os vegetais conforme a estação.','ingredientes;legumes;prato'],
['poda','Ferramentas','A tesoura certa para podar','Para galhos verdes finos, escolha tesoura de poda afiada e higienizada. Use luvas e não force a ferramenta em galhos grossos.','tesoura;galho;poda'],
['lanche','Lanches','Iogurte com fruta e aveia','Misture iogurte natural, fruta picada e aveia. Escolha ingredientes adequados às suas restrições alimentares.','fruta;aveia;tigela'],
['praga','Pragas','Observe antes de combater','Inspecione o verso das folhas e isole plantas infestadas. Identifique a praga antes de escolher um controle apropriado.','folha;inspeção;muda'],
['feijao','Nutrição','Feijão no cotidiano','Feijões fornecem fibras e proteínas vegetais. Cozinhe completamente e combine com outros alimentos variados.','grãos;cozimento;refeição'],
['semente','Plantio','Sementeiras reaproveitadas','Use recipientes limpos com furos de drenagem. Respeite a profundidade indicada para cada espécie e evite encharcar.','sementes;recipiente;mudas'],
['jantar','Mini receita','Sopa de legumes','Cozinhe cenoura, abóbora e outros legumes até ficarem macios. Tempere a gosto e sirva quente.','legumes;panela;sopa'],
['polinizador','Biodiversidade','Flores para polinizadores','Cultive espécies floríferas adequadas à região e evite pulverizar inseticidas sobre flores visitadas por abelhas.','flores;jardim;polinizadores'],
['fruta','Frutas','Frutas da estação','Escolha frutas da estação e higienize antes de consumir. Varie as espécies ao longo da semana.','frutas;lavagem;porção']
].map(([id,category,title,body,steps])=>({id,category,title,body,steps:steps.split(';')}));
const dateKey=()=>new Intl.DateTimeFormat('en-CA',{timeZone:'America/Sao_Paulo',year:'numeric',month:'2-digit',day:'2-digit'}).formatToParts().reduce((a,p)=>(a[p.type]=p.value,a),{});
function day(){const p=dateKey();return p.year+'-'+p.month+'-'+p.day}
function pair(key){const n=Math.floor((Date.parse(key+'T00:00:00Z')-epoch)/86400000);const pairs=tips.length/2;const k=((n%pairs)+pairs)%pairs;return [tips[k*2],tips[k*2+1]]}
const style=document.createElement('style');style.textContent=`
#raiz-sabedoria{grid-column:1/-1;box-sizing:border-box;width:100%;min-width:0;padding:clamp(14px,2.4vw,28px);border-radius:24px;background:linear-gradient(135deg,#153526,#244b37);color:#f7efdc;border:1px solid #bca371;box-shadow:0 12px 30px #0a211b44;margin:12px 0;overflow:hidden}
#raiz-sabedoria h2,#raiz-sabedoria h3{color:#f4deb0;margin:0;line-height:1.3}
#raiz-sabedoria h2{color:#E7CC93!important;-webkit-text-fill-color:#E7CC93!important;-webkit-text-stroke:0!important;background:none!important;text-shadow:0 2px 5px #0005!important;filter:none!important}
#raiz-sabedoria .sd-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:16px}
#raiz-sabedoria .sd-card{background:linear-gradient(125deg,#ffffff17,#ffffff06);border:1px solid #ffffff26;border-radius:16px;overflow:hidden;min-width:0}
#raiz-sabedoria .sd-copy{padding:14px;display:grid;gap:8px}
#raiz-sabedoria p{margin:0;color:#f0f3e9;font-size:14px;line-height:1.55}
#raiz-sabedoria .sd-cat,#raiz-sabedoria small{color:#e7cc93;font-size:12px}
#raiz-sabedoria .sd-view{aspect-ratio:16/9;overflow:hidden;position:relative;background:#193e2b}
#raiz-sabedoria .sd-track{height:100%;transition:transform .85s ease;will-change:transform}
#raiz-sabedoria .sd-slide{height:100%;width:100%;display:grid;place-items:center;position:relative;background:radial-gradient(ellipse at top,#597a4b,#183e2b)}
#raiz-sabedoria .sd-slide img{width:100%;height:100%;object-fit:cover;display:block}
#raiz-sabedoria .sd-illustration{display:grid;place-items:center;gap:4px;color:#f7e6bd;font-weight:700;text-align:center}
#raiz-sabedoria .sd-illustration span{font-size:clamp(28px,5vw,70px);line-height:1}
#raiz-sabedoria button{color:#f4deb0;background:#183b2b;border:1px solid #c2aa77;border-radius:15px;padding:6px 12px;font:inherit;cursor:pointer}
#raiz-sabedoria .sd-controls{display:flex;gap:8px;justify-content:center;align-items:center;padding:8px}
#raiz-sabedoria .sd-heading{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
#raiz-sabedoria .sd-date{font-size:12px;color:#e7cc93;font-weight:600}
#raiz-sabedoria .sd-footer{margin-top:14px;text-align:center}
@media(max-width:560px){#raiz-sabedoria .sd-grid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){#raiz-sabedoria .sd-track{transition:none}}
`;document.head.append(style);
const el=(tag,cls,txt)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(txt)n.textContent=txt;return n};
let panel=null,shown='',timers=[],refreshTimer;
const icons={pet:['♻','🪴','🌱'],aveia:['🍌','🥣','🥛'],tomate:['🌱','💧','🍅'],cha:['🌿','♨','🍵'],composto:['🍂','♻','🪴'],almoco:['🥕','🥦','🍽'],poda:['✂','🌿','🪴'],lanche:['🍎','🌾','🥣'],praga:['🍃','🔍','🌱'],feijao:['🫘','🍲','🍽'],semente:['🌱','🪴','🌿'],jantar:['🥕','🍲','🥣'],polinizador:['🌼','🌻','🐝'],fruta:['🍎','💧','🍊']};
function stop(){timers.forEach(clearInterval);timers=[]}
function valid(t){return t&&typeof t.title==='string'&&t.title.trim()&&typeof t.body==='string'&&t.body.trim()&&typeof t.category==='string'&&Array.isArray(t.steps)&&t.steps.length===3}
function card(t,i){const a=el('article','sd-card'),v=el('div','sd-view'),track=el('div','sd-track'),ctl=el('div','sd-controls');v.append(track);a.append(v);
for(let j=0;j<3;j++){const s=el('div','sd-slide'),placeholder=el('div','sd-illustration');placeholder.append(el('span','',icons[t.id]?.[j]||'🌿'),el('div','',t.steps[j]));s.append(placeholder);
const photo=t.images?.[j];if(photo&&typeof photo.url==='string'&&photo.url.startsWith('https://')&&photo.alt){const img=el('img');img.alt=photo.alt;img.decoding='async';img.loading='lazy';img.addEventListener('load',()=>{placeholder.hidden=true;placeholder.style.display='none'},{once:true});img.addEventListener('error',()=>img.remove(),{once:true});s.append(img)}track.append(s)}
const reduced=matchMedia('(prefers-reduced-motion: reduce)');let paused=reduced.matches,hover=false,k=0;const prev=el('button','','↑'),next=el('button','','↓'),toggle=el('button','',paused?'Reproduzir':'Pausar'),dots=el('small','','1 / 3');for(const [b,label] of [[prev,'Imagem anterior'],[next,'Próxima imagem'],[toggle,'Pausar ou reproduzir animação']]){b.type='button';b.setAttribute('aria-label',label)}function show(n){k=(n+3)%3;track.style.transform='translateY(-'+(k*100)+'%)';dots.textContent=(k+1)+' / 3'}prev.onclick=()=>show(k-1);next.onclick=()=>show(k+1);toggle.onclick=()=>{paused=!paused;toggle.textContent=paused?'Reproduzir':'Pausar'};v.onmouseenter=()=>hover=true;v.onmouseleave=()=>hover=false;ctl.append(prev,dots,next,toggle);a.append(ctl);
const copy=el('div','sd-copy');copy.append(el('small','sd-cat',t.category.toUpperCase()),el('h3','',t.title),el('p','',t.body));a.append(copy);
timers.push(setInterval(()=>{if(!paused&&!hover&&!document.hidden&&a.isConnected)show(k+1)},5000+i*700));return a}
async function getPair(key){try{const r=await fetch('/api/sabedoria-do-dia?dia='+encodeURIComponent(key),{cache:'no-store',signal:AbortSignal.timeout(4000)});if(r.ok){const d=await r.json();if(d.date===key&&Array.isArray(d.tips)&&d.tips.length===2&&d.tips.every(valid)&&d.tips[0].id!==d.tips[1].id&&d.tips.every(t=>Array.isArray(t.images)&&t.images.length===3&&t.images.every(p=>p?.url?.startsWith('https://')&&p.alt)))return {items:d.tips,preview:false}}}catch{}return {items:pair(key),preview:true}}
let generation=0;
async function render(force=false){if(!panel?.isConnected)return;const key=day();if(!force&&shown===key)return;const g=++generation;const p=panel;const data=await getPair(key);if(g!==generation||!p.isConnected||day()!==key)return;stop();p.replaceChildren();const heading=el('div','sd-heading');const stamp=el('time','sd-date',new Intl.DateTimeFormat('pt-BR',{timeZone:'UTC',day:'numeric',month:'long',year:'numeric'}).format(new Date(key+'T00:00:00Z')));stamp.dateTime=key;heading.append(el('h2','','🌿 Sabedoria do Dia'),stamp);p.append(heading,el('p','','Cultivando conhecimento, uma descoberta de cada vez.'));const grid=el('div','sd-grid');data.items.forEach((t,i)=>grid.append(card(t,i)));p.append(grid,el('p','sd-footer',data.preview?'Prévia de testes · ilustrações temporárias · duas descobertas por dia':'Duas novas descobertas todos os dias'));shown=key}
window.raizSabedoria={mount(container,visible){if(!visible){panel?.remove();stop();shown='';generation++;return}const cards=[...container.children].filter(n=>n.classList.contains('produto'));if(cards.length<2)return;let cols=getComputedStyle(container).gridTemplateColumns.trim().split(/\s+/).length;cols=Math.max(1,cols);let rows=Math.ceil(cards.length/cols),offset=Math.min(cards.length-1,Math.max(1,Math.floor(rows/2)*cols));if(!panel){panel=el('section');panel.id='raiz-sabedoria';panel.setAttribute('aria-label','Sabedoria do Dia')}const needs=!panel.isConnected;if(needs||panel.previousElementSibling!==cards[offset-1])cards[offset-1].after(panel);if(needs||!panel.children.length){shown='';void render(true)}},};
let width=innerWidth;addEventListener('resize',()=>{if(width!==innerWidth&&panel?.isConnected){width=innerWidth;window.raizSabedoria.mount(panel.parentElement,true)}});// A data é conferida a cada 30s: mantém a troca diária perto da meia-noite sem polling excessivo.
 refreshTimer=setInterval(()=>void render(),30000);document.addEventListener('visibilitychange',()=>{if(!document.hidden)void render()});
})();
