'use strict';
const $=id=>document.getElementById(id);
const repo='https://github.com/jadysfoo/x-algorithm-skill';
const raw='https://raw.githubusercontent.com/jadysfoo/x-algorithm-skill/main/';
const root=new URL(location.href);
let zh=(root.searchParams.get('lang')||navigator.language).toLowerCase().startsWith('zh');
let full=false, revised=true, version='1.1.0', seq=0;
const tr=(a,b)=>zh?b:a;
function setDark(value){
 document.documentElement.classList.toggle('dark',value);
 $('theme').setAttribute('aria-pressed',String(value));
}
let preferred;
try{preferred=localStorage.getItem('theme')}catch{}
setDark(preferred?preferred==='dark':matchMedia('(prefers-color-scheme:dark)').matches);
$('theme').onclick=()=>{const value=!document.documentElement.classList.contains('dark');setDark(value);try{localStorage.setItem('theme',value?'dark':'light')}catch{}};
function example(){
 $('before').setAttribute('aria-pressed',String(!revised));
 $('after').setAttribute('aria-pressed',String(revised));
 $('score').textContent=revised?84:57;
 document.querySelector('.ring').style.setProperty('--v',revised?'84%':'57%');
 $('sample').textContent=revised?tr('You can now export your notes to CSV on desktop. Look for Export in the File menu.','现在可以在桌面端把笔记导出为 CSV 了。打开「文件」菜单，选择「导出」即可。'):tr('It’s finally here! Look under File → Export. CSV for your notes! Desktop only for now.','终于来了！在「文件」里找「导出」。笔记可以导出 CSV 了！暂时只有桌面端。');
 $('note').textContent=revised?tr('The first line names the feature.','第一句就点明了具体功能。'):tr('The feature gets buried.','读到后半段才知道新功能。');
}
$('before').onclick=()=>{revised=false;example()};
$('after').onclick=()=>{revised=true;example()};
const ids=['muse','chatgpt','codex','claude','other'];
const active=()=>ids.includes(location.hash.slice(1))?location.hash.slice(1):'muse';
function makeLink(url,label,primary=false){
 const a=document.createElement('a');a.href=url;a.textContent=label;if(primary)a.className='primary';a.target='_blank';a.rel='noopener';$('links').append(a)
}
const memo=new Map();
async function getFile(path){
 if(memo.has(path))return memo.get(path);
 for(const url of ['./'+path,raw+path]){
  try{
   const r=await fetch(url,{cache:'no-cache',signal:AbortSignal.timeout(8500)});
   if(!r.ok)continue;
   const text=(await r.text()).trim();
   if(!text||text.startsWith('<')||(path.includes('SPACE.')&&!text.includes('## 28'))|| (path.includes('INSTALL.')&&!text.includes('/muse/SPACE')))continue;
   memo.set(path,text);return text
  }catch{}
 }
 throw new Error('unavailable');
}
async function render(){
 const id=active(),num=++seq;
 for(const a of $('platforms').children)a.setAttribute('aria-current',String(a.hash==='#'+id));
 const data={
  muse:['＋ Add to Muse','＋ 添加到 Muse','Copy the short prompt into a new Muse chat and send it. Muse will be asked to create your private X Algorithm Studio Space.','复制简短指令，粘贴到 Muse 新对话并发送，让它为你创建独立的 X Algorithm Studio 私人空间。'],
  chatgpt:['＋ Add to ChatGPT','＋ 添加到 ChatGPT','Create a ChatGPT Project. Upload the Markdown file to its sources, then paste the text below in Project instructions.','在 ChatGPT 新建项目，将单文件知识版上传到项目来源，再把下面的文字粘贴到项目指令。'],
  codex:['＋ Install in Codex','＋ 安装到 Codex','Download the ZIP. Extract its x-algorithm folder into .agents/skills/ in your project, then open Codex there.','下载 ZIP，将其中的 x-algorithm 文件夹解压到项目的 .agents/skills/ 下，再从该项目打开 Codex。'],
  claude:['＋ Install in Claude Code','＋ 安装到 Claude Code','Download the ZIP. Put its x-algorithm folder under .claude/skills/ in your project, then start a new session.','下载 ZIP，将其中的 x-algorithm 文件夹放到项目的 .claude/skills/ 下，再开启新会话。'],
  other:['↓ Download Skill','↓ 下载技能','Import the ZIP in a compatible agent, or attach the Markdown edition as context in a chat. Check your host’s file and script permissions.','支持技能导入的智能体可使用 ZIP。仅支持文件的环境可在会话中附加 Markdown 知识版。请先确认平台的文件和脚本权限。']
 }[id];
 $('title').textContent=data[+zh];$('guide').textContent=data[2+Number(zh)];
 $('links').replaceChildren();$('status').textContent='';$('tip').textContent='';
 const base=repo+'/releases/latest/download/x-algorithm-';
 if(id!=='muse'){
  if(id!=='chatgpt')makeLink(base+version+'.zip',tr('Download ZIP ↓','下载安装包 ↓'),true);
  if(['chatgpt','other'].includes(id))makeLink(base+'knowledge-'+version+'.md',tr('Download Markdown ↓','下载单文件知识版 ↓'),id==='chatgpt');
  makeLink(repo+'/blob/main/docs/installation'+(zh?'.zh-CN':'')+'.md',tr('Install guide ↗','安装说明 ↗'))
 }
 $('editor').hidden=id==='other';$('mode').style.display=id==='muse'?'flex':'none';$('source').hidden=id!=='muse';
 $('short').setAttribute('aria-pressed',String(!full));$('full').setAttribute('aria-pressed',String(full));
 $('copy').disabled=false;
 $('copy').textContent=id==='muse'?(full?tr('Copy full prompt','复制完整提示词'):tr('Copy short prompt','复制简短指令')):id==='chatgpt'?tr('Copy instructions','复制项目指令'):tr('Copy example','复制调用示例');
 if(id==='muse'){
  const path='muse/'+(full?'SPACE':'INSTALL')+(zh?'.zh-CN':'')+'.md';
  $('source').href=repo+'/blob/main/'+path;
  $('tip').textContent=tr('If Muse can’t read GitHub, paste the full prompt. Space features and scheduled updates depend on your account.','若 Muse 无法读取 GitHub，请改用完整版。空间功能和定时更新取决于账号权限。');
  $('copy').disabled=true;$('prompt').value=tr('Loading…','正在读取…');
  try{const value=await getFile(path);if(num!==seq)return;$('prompt').value=value;$('copy').disabled=false}
  catch{if(num===seq)$('prompt').value=tr('Unable to load. Open View source to copy the prompt.','加载失败，请点击「查看原文」从仓库复制。')}
 }else if(id==='chatgpt'){
  $('prompt').value=tr('Use the attached X Algorithm Skill Markdown for every X draft in this project. Match relevant evidence, assess the eight dimensions, check risk and preserve my facts, voice and language. Show an edited version and what changed. When I ask for final copy only, run the same checks silently. Never post on my behalf.','我在此项目提交 X 推文时，请使用已上传的 X Algorithm Skill 知识版。匹配相关公开依据，按八项标准审稿并检查风险，保留事实、语气和原语言。给出修改版及修改理由。要求只给成稿时仍执行相同检查。不要代发推文。');
  $('tip').textContent=tr('For workspaces with Skills upload enabled, the ZIP is also available in Releases.','有 Skills 上传权限的工作区也可从发布页获取 ZIP。')
 }else{
  $('prompt').value=(id==='codex'?'$':'/')+'x-algorithm '+tr('Review the draft below for a first-time reader. Preserve my voice and all factual limits.\n\n[Paste draft]','帮我从陌生读者的角度检查并优化这条推文，保留我的语气和事实限制。\n\n[粘贴草稿]');
  $('tip').textContent=tr('Check that SKILL.md is directly inside x-algorithm/.','请确认 SKILL.md 直接位于 x-algorithm/ 文件夹内。')
 }
}
$('copy').onclick=async()=>{
 const p=$('prompt');let ok=false;
 try{await navigator.clipboard.writeText(p.value);ok=true}catch{p.focus();p.select();try{ok=document.execCommand('copy')}catch{}}
 $('status').textContent=ok?(active()==='muse'?tr('Copied. Paste into Muse.','已复制，请粘贴到 Muse。'):tr('Copied','已复制')):tr('Select and copy the text manually.','请手动选择并复制文本。')
};
for(const key of ['short','full'])$(key).onclick=()=>{full=key==='full';render()};
function translate(){
 document.documentElement.lang=zh?'zh-CN':'en';
 document.querySelectorAll('[data-zh]').forEach(e=>{e.dataset.en??=e.textContent;e.textContent=zh?e.dataset.zh:e.dataset.en});
 $('lang').textContent=zh?'EN':'中文';$('theme').ariaLabel=tr('Dark theme','深色主题');
 $('release').textContent=tr('Latest release ↗','最新发布 ↗');example();render();
}
$('lang').onclick=()=>{zh=!zh;const url=new URL(location.href);url.searchParams.set('lang',zh?'zh':'en');history.replaceState(null,'',url);translate()};
function go(){full=false;render();if(ids.includes(location.hash.slice(1)))$('install').scrollIntoView()}
window.addEventListener('hashchange',go);
document.querySelectorAll('a[href="#muse"]').forEach(a=>a.onclick=()=>{if(location.hash==='#muse')go()});
translate();if(ids.includes(location.hash.slice(1)))$('install').scrollIntoView();
(async()=>{
 try{
  const [info,list]=await Promise.all(['algorithm-version','algorithm-rules'].map(async key=>JSON.parse(await getFile('data/'+key+'.json'))));
  if(!/^\d+\.\d+\.\d+$/.test(info.skill_version)||!Array.isArray(list))return;
  $('ver').textContent='v'+info.skill_version;$('kv').textContent=info.knowledge_version;$('date').textContent=info.last_verified_at.slice(0,10);$('rules').textContent=list.length+' ↗';
  if(version!==info.skill_version){version=info.skill_version;render()}
 }catch{}
})();
const canvas=document.querySelector('canvas');
function paint(){
 const w=canvas.clientWidth,h=canvas.clientHeight;
 canvas.width=w*2;canvas.height=h*2;
 const ctx=canvas.getContext('2d');ctx.scale(2,2);
 for(let j=0;j<49;j++){
  ctx.beginPath();
  for(let i=0;i<=w;i+=2){
   const x=i/w,k=j/49;
   const y=h*(.57+.3*k-(.24+.08*k)*Math.sin(x*6.5-3.65+k*1.9)-.26*x);
   ctx.lineTo(i,y)
  }
  ctx.lineWidth=.8;ctx.strokeStyle='rgba(79,143,255,'+(.08+.55*(1-j/49))+')';ctx.stroke()
 }
}
new ResizeObserver(paint).observe(canvas);
