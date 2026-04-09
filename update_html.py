# -*- coding: utf-8 -*-
import codecs

path = r'C:\Users\fpszl\Desktop\1\振东科技中心局域网共享软件-新版\public\index.html'

html = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>振东科技中心局域网共享软件</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Microsoft YaHei;background:linear-gradient(135deg,#667eea,#764ba2);min-height:100vh}
.lg{display:flex;justify-content:center;align-items:center;min-height:100vh;padding:20px}
.lb{background:rgba(255,255,255,0.95);border-radius:16px;padding:48px;width:100%;max-width:420px;box-shadow:0 20px 60px rgba(0,0,0,0.3);text-align:center}
.li{width:80px;height:80px;background:linear-gradient(135deg,#6366f1,#f472b6);border-radius:20px;margin:0 auto 24px;display:flex;align-items:center;justify-content:center;font-size:36px}
.lb h1{color:#1e293b;margin-bottom:8px;font-size:26px}
.lb p{color:#64748b;margin-bottom:32px}
.lb input,.lb select{width:100%;padding:16px;border:2px solid #e2e8f0;border-radius:12px;font-size:15px;margin-bottom:16px}
.lb button{width:100%;padding:16px;background:linear-gradient(135deg,#6366f1,#4f46e5);color:#fff;border:none;border-radius:12px;font-size:16px;cursor:pointer}
.ms{display:none}
.ms.on{display:block}
.h{background:rgba(255,255,255,0.95);padding:16px 32px;display:flex;justify-content:space-between;align-items:center;box-shadow:0 4px 10px rgba(0,0,0,0.1)}
.hl{display:flex;align-items:center;gap:16px}
.hl .lo{width:40px;height:40px;background:linear-gradient(135deg,#6366f1,#f472b6);border-radius:10px;display:flex;align-items:center;justify-content:center}
.hl h1{color:#1e293b;font-size:18px}
.hr{display:flex;align-items:center;gap:16px}
.ub{background:linear-gradient(135deg,#6366f1,#818cf8);color:#fff;padding:8px 20px;border-radius:20px;font-size:14px}
.btn{padding:10px 20px;border:none;border-radius:12px;cursor:pointer;font-size:14px}
.bp{background:linear-gradient(135deg,#6366f1,#4f46e5);color:#fff}
.br{background:#f8fafc;color:#64748b;border:1px solid #e2e8f0}
.br:hover{background:#ef4444;color:#fff}
.ct{display:flex;height:calc(100vh - 68px)}
.sb{width:240px;background:rgba(255,255,255,0.9);padding:24px 0}
.mi{padding:14px 28px;cursor:pointer;display:flex;align-items:center;gap:14px;color:#64748b;margin:4px 12px;border-radius:12px}
.mi:hover{background:rgba(99,102,241,0.1)}
.mi.ac{background:linear-gradient(135deg,#6366f1,#4f46e5);color:#fff}
.cnt{flex:1;padding:28px;overflow-y:auto}
.sec{display:none}
.sec.on{display:block}
.sh{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px}
.sh h2{color:#fff;font-size:24px}
.sg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-bottom:28px}
.sc{background:rgba(255,255,255,0.95);border-radius:16px;padding:20px;display:flex;align-items:center;gap:16px;box-shadow:0 4px 10px rgba(0,0,0,0.1)}
.si{width:50px;height:50px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:24px}
.si.f1{background:linear-gradient(135deg,#6366f1,#818cf8)}
.si.f2{background:linear-gradient(135deg,#f472b6,#f9a8d4)}
.si.f3{background:linear-gradient(135deg,#10b981,#34d399)}
.si.f4{background:linear-gradient(135deg,#f59e0b,#fbbf24)}
.sh3{font-size:24px;font-weight:700;color:#1e293b}
.sp{font-size:13px;color:#64748b}
.cats{display:flex;gap:8px;margin-bottom:20px;flex-wrap:wrap}
.cb{padding:10px 20px;background:rgba(255,255,255,0.8);border:none;border-radius:20px;cursor:pointer;font-size:14px;color:#64748b}
.cb:hover{background:#fff}
.cb.ac{background:linear-gradient(135deg,#6366f1,#4f46e5);color:#fff}
.fb{display:flex;gap:12px;flex-wrap:wrap;margin-bottom:24px}
.fb select,.fb input{padding:10px 16px;border:none;border-radius:12px;background:rgba(255,255,255,0.95);font-size:14px;min-width:140px;box-shadow:0 4px 10px rgba(0,0,0,0.1)}
.fb input{flex:1;min-width:200px}
.fg{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:20px}
.fc{background:rgba(255,255,255,0.95);border-radius:16px;padding:24px;text-align:center;box-shadow:0 4px 10px rgba(0,0,0,0.1);position:relative;overflow:hidden}
.fc::before{content:'';position:absolute;top:0;left:0;right:0;height:4px;background:linear-gradient(90deg,#6366f1,#f472b6)}
.fc:hover{transform:translateY(-6px)}
.fi{font-size:52px;margin-bottom:16px}
.fn{font-weight:600;color:#1e293b;margin-bottom:8px;word-break:break-all;font-size:14px}
.fm{color:#64748b;font-size:12px;margin-bottom:16px}
.ft{display:flex;justify-content:center;gap:6px;margin-bottom:16px}
.ft span{padding:4px 10px;border-radius:20px;font-size:11px;font-weight:500}
.td{background:rgba(99,102,241,0.1);color:#6366f1}
.tc{background:rgba(244,114,182,0.1);color:#f472b6}
.tr{background:rgba(239,68,68,0.1);color:#ef4444}
.fa{display:flex;justify-content:center;gap:8px}
.uc{background:rgba(255,255,255,0.95);border-radius:16px;padding:32px;box-shadow:0 10px 20px rgba(0,0,0,0.1)}
.ua{border:3px dashed #cbd5e1;border-radius:16px;padding:60px;text-align:center;margin-bottom:24px;cursor:pointer;background:#f8fafc}
.uo{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:24px}
.fg2 label{display:block;margin-bottom:8px;font-weight:500;color:#1e293b}
.fg2 select{width:100%;padding:12px;border:2px solid #e2e8f0;border-radius:12px;font-size:14px}
.cc{background:rgba(255,255,255,0.95);border-radius:16px;height:calc(100vh - 180px);display:flex;flex-direction:column;box-shadow:0 10px 20px rgba(0,0,0,0.1)}
.ch{padding:20px 24px;border-bottom:1px solid #e2e8f0}
.cm{flex:1;padding:24px;overflow-y:auto;background:#f8fafc}
.cm2{margin-bottom:20px}
.cm2 .mh{display:flex;align-items:center;gap:10px;margin-bottom:6px}
.cm2 .u{font-weight:600;color:#6366f1}
.cm2 .t{color:#94a3b8;font-size:12px}
.cm2 .txt{background:#fff;padding:14px 18px;border-radius:12px;display:inline-block;max-width:70%}
.cm2.me{text-align:right}
.cm2.me .txt{background:linear-gradient(135deg,#6366f1,#4f46e5);color:#fff}
.ci{padding:20px;border-top:1px solid #e2e8f0;display:flex;gap:12px;background:#fff}
.ci input{flex:1;padding:14px 20px;border:2px solid #e2e8f0;border-radius:12px}
.ds{background:rgba(255,255,255,0.95);border-radius:16px;padding:28px;box-shadow:0 10px 20px rgba(0,0,0,0.1)}
.af{display:flex;gap:12px;margin-bottom:24px}
.af input{flex:1;padding:14px 20px;border:2px solid #e2e8f0;border-radius:12px}
.dg{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:20px}
.dc{background:#f8fafc;border-radius:16px;padding:24px;border:2px solid transparent}
.dc:hover{border-color:#6366f1}
.dc .dn{display:flex;align-items:center;gap:12px;font-size:18px;font-weight:600;color:#1e293b}
.dc .dp{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.dc .dp span{padding:6px 14px;border-radius:20px;font-size:12px}
.da{background:rgba(16,185,129,0.1);color:#10b981}
.db{background:rgba(239,68,68,0.1);color:#ef4444}
.dc .dac{margin-top:16px;padding-top:16px;border-top:1px solid #e2e8f0;display:flex;gap:10px}
.md{display:none;position:fixed;top:0;left:0;width:100%;height:100%;background:rgba(0,0,0,0.5);justify-content:center;align-items:center;z-index:1000}
.md.sh{display:flex}
.mdc{background:#fff;border-radius:16px;padding:32px;width:90%;max-width:420px}
.mdh{display:flex;justify-content:space-between;margin-bottom:24px}
.mdh h3{color:#1e293b;font-size:20px}
.cb2{background:none;border:none;font-size:28px;cursor:pointer;color:#64748b}
.po{display:flex;justify-content:space-between;align-items:center;padding:16px 0;border-bottom:1px solid #f1f5f9}
.tg{position:relative;width:52px;height:28px;background:#e2e8f0;border-radius:14px;cursor:pointer}
.tg.on{background:linear-gradient(135deg,#6366f1,#4f46e5)}
.tg::after{content:'';position:absolute;top:3px;left:3px;width:22px;height:22px;background:#fff;border-radius:50%}
.tg.on::after{left:27px}
.ma{margin-top:24px}
.tst{position:fixed;bottom:28px;right:28px;padding:16px 28px;border-radius:12px;color:#fff;display:none;z-index:1001}
.tst.sh{display:block}
.tst.e{background:#ef4444}
.tst.s{background:#10b981}
</style>
</head>
<body>
<div id="loginScreen" class="lg">
<div class="lb">
<div class="li">F</div>
<h1>振东科技中心</h1>
<p>局域网文件共享与协作平台</p>
<input type="text" id="username" placeholder="请输入您的姓名">
<select id="userDept"><option value="">选择部门</option></select>
<button onclick="login()">进入系统</button>
</div>
</div>
<div id="mainScreen" class="ms">
<header class="h">
<div class="hl"><div class="lo">F</div><h1>振东科技中心局域网共享软件</h1></div>
<div class="hr"><span class="ub" id="currentUser"></span><button class="btn br" onclick="logout()">退出登录</button></div>
</header>
<div class="ct">
<nav class="sb">
<div class="mi ac" onclick="showSection('files')">F 文件管理</div>
<div class="mi" onclick="showSection('upload')">U 上传文件</div>
<div class="mi" onclick="showSection('chat')">C 局域网聊天</div>
<div class="mi" onclick="showSection('dept')">D 部门管理</div>
</nav>
<main class="cnt">
<div class="sg">
<div class="sc"><div class="si f1">f</div><div><div class="sh3" id="statFiles">0</div><div class="sp">文件总数</div></div></div>
<div class="sc"><div class="si f2">u</div><div><div class="sh3" id="statDepts">0</div><div class="sp">部门数量</div></div></div>
<div class="sc"><div class="si f3">s</div><div><div class="sh3" id="statStorage">0 KB</div><div class="sp">存储空间</div></div></div>
<div class="sc"><div class="si f4">m</div><div><div class="sh3" id="statMsgs">0</div><div class="sp">聊天消息</div></div></div>
</div>
<section id="filesSection" class="sec on">
<div class="sh"><h2>F 文件管理</h2><button class="btn bp" onclick="loadFiles()">刷新</button></div>
<div class="cats">
<button class="cb ac" data-cat="全部" onclick="setCategory(this)">全部</button>
<button class="cb" data-cat="文档" onclick="setCategory(this)">文档</button>
<button class="cb" data-cat="图片" onclick="setCategory(this)">图片</button>
<button class="cb" data-cat="视频" onclick="setCategory(this)">视频</button>
<button class="cb" data-cat="音频" onclick="setCategory(this)">音频</button>
<button class="cb" data-cat="压缩包" onclick="setCategory(this)">压缩包</button>
<button class="cb" data-cat="程序" onclick="setCategory(this)">程序</button>
<button class="cb" data-cat="其他" onclick="setCategory(this)">其他</button>
</div>
<div class="fb">
<select id="filterDept" onchange="loadFiles()"><option value="全部">全部部门</option></select>
<input type="text" id="searchInput" placeholder="搜索文件名..." oninput="loadFiles()">
</div>
<div id="fileList" class="fg"></div>
</section>
<section id="uploadSection" class="sec">
<div class="sh"><h2>U 上传文件</h2></div>
<div class="uc">
<div class="ua" id="dropZone"><div style="font-size:56px">F</div><p>拖拽文件到此处或点击选择</p></div>
<input type="file" id="fileInput" multiple style="display:none">
<div class="uo">
<div class="fg2"><label>所属部门</label><select id="uploadDept"></select></div>
<div class="fg2"><label>文件分类</label><select id="uploadCategory"><option value="文档">文档</option><option value="图片">图片</option><option value="视频">视频</option><option value="音频">音频</option><option value="压缩包">压缩包</option><option value="程序">程序</option><option value="其他">其他</option></select></div>
<div class="fg2"><label>权限设置</label><select id="uploadReadonly"><option value="false">可修改删除</option><option value="true">只读</option></select></div>
</div>
<button class="btn bp" style="width:100%" onclick="document.getElementById('fileInput').click()">选择文件上传</button>
</div>
</section>
<section id="chatSection" class="sec">
<div class="sh"><h2>C 局域网聊天</h2></div>
<div class="cc">
<div class="ch"><h3>公共聊天室</h3></div>
<div id="chatMessages" class="cm"></div>
<div class="ci"><input type="text" id="chatInput" placeholder="输入消息..." onkeypress="if(event.key==='Enter')sendMessage()"><button class="btn bp" onclick="sendMessage()">发送</button></div>
</div>
</section>
<section id="deptSection" class="sec">
<div class="sh"><h2>D 部门管理</h2></div>
<div class="ds">
<div class="af"><input type="text" id="newDept" placeholder="输入新部门名称"><button class="btn bp" onclick="addDept()">添加部门</button></div>
<div id="deptList" class="dg"></div>
</div>
</section>
</main>
</div>
</div>
<div id="permModal" class="md">
<div class="mdc">
<div class="mdh"><h3 id="permModalTitle">部门权限设置</h3><button class="cb2" onclick="closePermModal()">x</button></div>
<div class="po"><span>上传权限</span><div id="toggleUpload" class="tg" onclick="togglePerm('upload')"></div></div>
<div class="po"><span>删除权限</span><div id="toggleDelete" class="tg" onclick="togglePerm('delete')"></div></div>
<div class="po"><span>下载权限</span><div id="toggleDownload" class="tg" onclick="togglePerm('download')"></div></div>
<div class="ma"><button class="btn bp" style="width:100%" onclick="savePerms()">保存设置</button></div>
</div>
</div>
<div id="toast" class="tst"></div>
<script>
var cu='',cd='',files=[],depts=[],editing=null,cat='全部',msgs=[];
async function init(){
  var r=await fetch('/api/departments');
  var d=await r.json();
  depts=d.departments;
  ['userDept','filterDept','uploadDept'].forEach(function(id){
    var el=document.getElementById(id);
    el.innerHTML='';
    if(id==='filterDept')el.innerHTML='<option value="全部">全部部门</option>';
    else el.innerHTML='<option value="">选择部门</option>';
    depts.forEach(function(dept){
      var n=dept.name||dept;
      el.innerHTML+='<option value="'+n+'">'+n+'</option>';
    });
  });
  updateStats();
}
init();
function login(){
  var name=document.getElementById('username').value.trim();
  if(!name){alert('请输入姓名');return;}
  cu=name;cd=document.getElementById('userDept').value;
  document.getElementById('currentUser').textContent=name+(cd?' ('+cd+')':'');
  document.getElementById('loginScreen').style.display='none';
  document.getElementById('mainScreen').classList.add('on');
  loadFiles();loadDepts();loadMessages();
}
function logout(){
  document.getElementById('mainScreen').classList.remove('on');
  document.getElementById('loginScreen').style.display='flex';
}
function showSection(name){
  document.querySelectorAll('.sec').forEach(function(s){s.classList.remove('on')});
  document.getElementById(name+'Section').classList.add('on');
  document.querySelectorAll('.mi').forEach(function(m){m.classList.remove('ac')});
  event.target.closest('.mi').classList.add('ac');
}
function setCategory(el){
  document.querySelectorAll('.cb').forEach(function(t){t.classList.remove('ac')});
  el.classList.add('ac');cat=el.getAttribute('data-cat');loadFiles();
}
async function loadFiles(){
  var dept=document.getElementById('filterDept').value;
  var search=document.getElementById('searchInput').value.toLowerCase();
  var url='/api/files'+(dept&&dept!=='全部'?'?department='+encodeURIComponent(dept):'');
  var r=await fetch(url);
  var d=await r.json();
  files=d.files.filter(function(f){
    return(cat==='全部'||f.category===cat)&&(!search||f.name.toLowerCase().indexOf(search)>-1);
  });
  renderFiles();updateStats();
}
function renderFiles(){
  var el=document.getElementById('fileList');
  if(!files.length)return el.innerHTML='<p style="color:#fff;text-align:center;padding:60px">暂无文件，请上传</p>';
  var html='';
  files.forEach(function(f){
    html+='<div class="fc"><div class="fi">'+getIcon(f.category)+'</div><div class="fn">'+f.name+'</div><div class="fm">'+formatSize(f.size)+' | '+f.uploader+'<br>'+f.department+' - '+f.category+'</div><div class="ft"><span class="td">'+f.department+'</span><span class="tc">'+f.category+'</span>'+(f.readonly?'<span class="tr">只读</span>':'')+'</div><div class="fa"><a href="'+f.path+'" download="'+f.name+'" class="btn bp">下载</a>'+(!f.readonly?'<button class="btn" style="background:#ef4444;color:#fff" onclick="deleteFile(\''+f.id+'\')">删除</button>':'')+'</div></div>';
  });
  el.innerHTML=html;
}
function getIcon(c){return{'文档':'D','图片':'P','视频':'V','音频':'A','压缩包':'Z','程序':'S'}[c]||'F'}
function formatSize(b){return b<1024?b+' B':b<1048576?(b/1024).toFixed(1)+' KB':(b/1048576).toFixed(1)+' MB'}
async function deleteFile(id){if(!confirm('确定删除?'))return;var r=await fetch('/api/files/'+id,{method:'DELETE'});var d=await r.json();if(d.error)toast(d.error,'e');else{toast('已删除','s');loadFiles();}}
var dz=document.getElementById('dropZone'),fi=document.getElementById('fileInput');
dz.onclick=function(){fi.click()};
dz.ondragover=function(e){e.preventDefault()};
dz.ondrop=function(e){e.preventDefault();uploadFiles(e.dataTransfer.files)};
fi.onchange=function(){uploadFiles(fi.files)};
async function uploadFiles(list){
  var dept=document.getElementById('uploadDept').value||'公共',cat=document.getElementById('uploadCategory').value,ro=document.getElementById('uploadReadonly').value;
  for(var i=0;i<list.length;i++){
    var fd=new FormData();
    fd.append('file',list[i]);fd.append('uploader',cu);fd.append('department',dept);fd.append('category',cat);fd.append('readonly',ro);
    var r=await fetch('/api/upload',{method:'POST',body:fd});
    var d=await r.json();
    if(d.error)toast(d.error,'e');
  }
  toast('上传完成','s');showSection('files');loadFiles();
}
async function loadMessages(){
  var r=await fetch('/api/messages');
  var d=await r.json();
  msgs=d.messages||[];
  var el=document.getElementById('chatMessages');
  var html='';
  msgs.forEach(function(m){
    html+='<div class="cm2 '+(m.user===cu?'me':'')+'"><div class="mh"><span class="u">'+m.user+'</span><span class="t">'+new Date(m.time).toLocaleString()+'</span></div><div class="txt">'+m.text+'</div></div>';
  });
  el.innerHTML=html;el.scrollTop=el.scrollHeight;updateStats();
}
async function sendMessage(){
  var i=document.getElementById('chatInput'),t=i.value.trim();
  if(!t)return;
  await fetch('/api/messages',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({user:cu,text:t})});
  i.value='';loadMessages();
}
async function loadDepts(){
  var r=await fetch('/api/departments');
  var d=await r.json();
  depts=d.departments;
  var el=document.getElementById('deptList');
  var html='';
  depts.forEach(function(dept){
    var n=dept.name||dept;
    var cu=dept.canUpload!==false;
    var cd=dept.canDelete===true;
    var dl=dept.canDownload!==false;
    html+='<div class="dc"><div class="dn">D '+n+'</div><div class="dp"><span class="'+(cu?'da':'db')+'">'+(cu?'v':'x')+'上传</span><span class="'+(cd?'da':'db')+'">'+(cd?'v':'x')+'删除</span><span class="'+(dl?'da':'db')+'">'+(dl?'v':'x')+'下载</span></div><div class="dac"><button class="btn bp" onclick="editDeptPerms(\''+n+'\')">权限设置</button></div></div>';
  });
  el.innerHTML=html;updateStats();
}
async function addDept(){
  var name=document.getElementById('newDept').value.trim();
  if(!name)return;
  await fetch('/api/departments',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name})});
  document.getElementById('newDept').value='';toast('已添加','s');loadDepts();init();
}
function editDeptPerms(name){
  editing=depts.find(function(d){return(d.name||d)===name});
  if(!editing)return;
  document.getElementById('permModalTitle').textContent=name+' - 权限设置';
  document.getElementById('toggleUpload').className='tg'+(editing.canUpload!==false?' on':'');
  document.getElementById('toggleDelete').className='tg'+(editing.canDelete===true?' on':'');
  document.getElementById('toggleDownload').className='tg'+(editing.canDownload!==false?' on':'');
  document.getElementById('permModal').classList.add('sh');
}
function closePermModal(){document.getElementById('permModal').classList.remove('sh');editing=null;}
function togglePerm(type){var el=document.getElementById('toggle'+type.charAt(0).toUpperCase()+type.slice(1));el.classList.toggle('on');}
async function savePerms(){
  if(!editing)return;
  var name=editing.name||editing;
  var perms={canUpload:document.getElementById('toggleUpload').classList.contains('on'),canDelete:document.getElementById('toggleDelete').classList.contains('on'),canDownload:document.getElementById('toggleDownload').classList.contains('on')};
  await fetch('/api/departments/'+encodeURIComponent(name),{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(perms)});
  toast('权限已更新','s');closePermModal();loadDepts();
}
function updateStats(){
  document.getElementById('statFiles').textContent=files.length;
  document.getElementById('statDepts').textContent=depts.length;
  var total=files.reduce(function(a,f){return a+f.size},0);
  document.getElementById('statStorage').textContent=formatSize(total);
  var ms=document.getElementById('statMsgs');
  if(ms)ms.textContent=msgs.length;
}
function toast(msg,type){var el=document.getElementById('toast');el.textContent=msg;el.className='tst sh '+(type||'');setTimeout(function(){el.classList.remove('sh')},2000);}
setInterval(function(){if(document.getElementById('chatSection').classList.contains('on'))loadMessages();},3000);
</script>
</body>
</html>'''

with codecs.open(path, 'w', 'utf-8-sig') as f:
    f.write(html)
print('Done: {} bytes'.format(len(html)))
