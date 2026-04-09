const http = require('http');
const fs = require('fs');
const path = require('path');
const express = require('express');
const multer = require('multer');

const app = express();
const PORT = 3000;

// Middleware
app.use(express.json({ limit: '50mb' }));
app.use(express.urlencoded({ extended: true, limit: '50mb' }));
app.use(express.static('public'));
app.use('/uploads', express.static('uploads'));

// Data storage
const DATA_FILE = path.join(__dirname, 'data', 'db.json');

function loadData() {
  try {
    if (fs.existsSync(DATA_FILE)) {
      const content = fs.readFileSync(DATA_FILE, 'utf8');
      return JSON.parse(content);
    }
  } catch (e) {
    console.error('Load data error:', e.message);
  }
  return {
    files: [],
    departments: [
      { name: '公共', canUpload: true, canDelete: true, canDownload: true },
      { name: '技术研发部', canUpload: true, canDelete: false, canDownload: true },
      { name: '市场部', canUpload: true, canDelete: false, canDownload: true },
      { name: '财务部', canUpload: true, canDelete: false, canDownload: true }
    ],
    users: [],
    messages: []
  };
}

function saveData(data) {
  try {
    fs.writeFileSync(DATA_FILE, JSON.stringify(data, null, 2), 'utf8');
  } catch (e) {
    console.error('Save data error:', e.message);
  }
}

// Get department permissions
function getDeptPermissions(deptName) {
  const data = loadData();
  const dept = data.departments.find(d => d.name === deptName);
  if (dept) {
    return { canUpload: dept.canUpload, canDelete: dept.canDelete, canDownload: dept.canDownload };
  }
  return { canUpload: true, canDelete: false, canDownload: true };
}

// Multer config
const storage = multer.diskStorage({
  destination: (req, file, cb) => cb(null, 'uploads/'),
  filename: (req, file, cb) => {
    const originalname = Buffer.from(file.originalname, 'latin1').toString('utf8');
    const uniqueName = Date.now() + '-' + originalname;
    cb(null, uniqueName);
  }
});
const upload = multer({ 
  storage,
  limits: { fileSize: 100 * 1024 * 1024 }
});

// API Routes
app.get('/api/files', (req, res) => {
  const data = loadData();
  const dept = req.query.department;
  let files = data.files;
  if (dept && dept !== '全部') {
    files = files.filter(f => f.department === dept);
  }
  res.json({ files: files });
});

app.get('/api/departments', (req, res) => {
  const data = loadData();
  res.json({ departments: data.departments });
});

app.get('/api/messages', (req, res) => {
  const data = loadData();
  res.json({ messages: data.messages });
});

// Upload file with permission check
app.post('/api/upload', upload.single('file'), (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: 'No file uploaded' });
  }
  
  const department = req.body.department || '公共';
  const perms = getDeptPermissions(department);
  
  if (!perms.canUpload) {
    // Delete uploaded file
    fs.unlinkSync(req.file.path);
    return res.status(403).json({ error: '该部门没有上传权限' });
  }
  
  const originalname = Buffer.from(req.file.originalname, 'latin1').toString('utf8');
  
  const data = loadData();
  const file = {
    id: Date.now().toString(),
    name: originalname,
    path: '/uploads/' + req.file.filename,
    size: req.file.size,
    department: department,
    category: req.body.category || '其他',
    readonly: req.body.readonly === 'true',
    uploader: req.body.uploader || '匿名',
    uploadTime: new Date().toISOString()
  };
  
  data.files.push(file);
  saveData(data);
  
  console.log('File uploaded:', originalname, 'to', department);
  res.json({ success: true, file });
});

// Delete file with permission check
app.delete('/api/files/:id', (req, res) => {
  const data = loadData();
  const idx = data.files.findIndex(f => f.id === req.params.id);
  
  if (idx === -1) {
    return res.status(404).json({ error: 'File not found' });
  }
  
  const file = data.files[idx];
  const perms = getDeptPermissions(file.department);
  
  // Check permission: can delete if department allows OR file is not readonly
  if (!perms.canDelete && file.readonly) {
    return res.status(403).json({ error: '没有删除权限' });
  }
  
  try {
    const filePath = path.join(__dirname, file.path);
    if (fs.existsSync(filePath)) {
      fs.unlinkSync(filePath);
    }
  } catch (e) {
    console.error('Delete file error:', e.message);
  }
  
  data.files.splice(idx, 1);
  saveData(data);
  res.json({ success: true });
});

// Update file permissions (readonly status)
app.put('/api/files/:id/permission', (req, res) => {
  const data = loadData();
  const file = data.files.find(f => f.id === req.params.id);
  
  if (!file) {
    return res.status(404).json({ error: 'File not found' });
  }
  
  const perms = getDeptPermissions(file.department);
  if (!perms.canDelete) {
    return res.status(403).json({ error: '没有修改权限' });
  }
  
  if (typeof req.body.readonly === 'boolean') {
    file.readonly = req.body.readonly;
    saveData(data);
    res.json({ success: true, file });
  } else {
    res.status(400).json({ error: 'Invalid permission value' });
  }
});

// Add department
app.post('/api/departments', (req, res) => {
  const data = loadData();
  const name = req.body.name;
  if (name && !data.departments.find(d => d.name === name)) {
    data.departments.push({
      name: name,
      canUpload: true,
      canDelete: false,
      canDownload: true
    });
    saveData(data);
  }
  res.json({ departments: data.departments });
});

// Update department permissions
app.put('/api/departments/:name', (req, res) => {
  const data = loadData();
  const dept = data.departments.find(d => d.name === req.params.name);
  if (dept) {
    if (typeof req.body.canUpload === 'boolean') dept.canUpload = req.body.canUpload;
    if (typeof req.body.canDelete === 'boolean') dept.canDelete = req.body.canDelete;
    if (typeof req.body.canDownload === 'boolean') dept.canDownload = req.body.canDownload;
    saveData(data);
    res.json({ success: true, department: dept });
  } else {
    res.status(404).json({ error: 'Department not found' });
  }
});

// Delete department
app.delete('/api/departments/:name', (req, res) => {
  const data = loadData();
  const idx = data.departments.findIndex(d => d.name === req.params.name);
  if (idx > -1) {
    data.departments.splice(idx, 1);
    saveData(data);
    res.json({ success: true });
  } else {
    res.status(404).json({ error: 'Department not found' });
  }
});

// Chat messages
app.post('/api/messages', (req, res) => {
  const data = loadData();
  const msg = {
    id: Date.now().toString(),
    user: req.body.user || '匿名',
    text: req.body.text || '',
    time: new Date().toISOString()
  };
  data.messages.push(msg);
  if (data.messages.length > 100) {
    data.messages = data.messages.slice(-100);
  }
  saveData(data);
  res.json({ success: true });
});

// Settings API - Logo and Background
const SETTINGS_FILE = path.join(__dirname, 'data', 'settings.json');
const UPLOADS_DIR = path.join(__dirname, 'uploads');

function loadSettings() {
  try {
    if (fs.existsSync(SETTINGS_FILE)) {
      return JSON.parse(fs.readFileSync(SETTINGS_FILE, 'utf8'));
    }
  } catch (e) {}
  return { logo: '', background: '' };
}

function saveSettings(settings) {
  fs.writeFileSync(SETTINGS_FILE, JSON.stringify(settings, null, 2), 'utf8');
}

app.get('/api/settings', (req, res) => {
  res.json(loadSettings());
});

app.put('/api/settings', (req, res) => {
  const settings = loadSettings();
  if (req.body.logo !== undefined) settings.logo = req.body.logo;
  if (req.body.background !== undefined) settings.background = req.body.background;
  saveSettings(settings);
  res.json({ success: true, settings });
});

app.post('/api/settings/upload', upload.single('file'), (req, res) => {
  if (!req.file) {
    return res.status(400).json({ error: 'No file uploaded' });
  }
  
  const type = req.body.type || 'logo';
  const url = '/uploads/' + req.file.filename;
  const settings = loadSettings();
  
  if (type === 'logo') {
    settings.logo = url;
  } else if (type === 'background') {
    settings.background = url;
  }
  
  saveSettings(settings);
  res.json({ success: true, url, type });
});

app.post('/api/settings/reset-bg', (req, res) => {
  const settings = loadSettings();
  settings.background = '';
  saveSettings(settings);
  res.json({ success: true });
});

app.post('/api/settings/reset-logo', (req, res) => {
  const settings = loadSettings();
  settings.logo = '';
  saveSettings(settings);
  res.json({ success: true });
});

// Error handling
app.use((err, req, res, next) => {
  console.error('Error:', err.message);
  res.status(500).json({ error: err.message });
});

// Start server
const server = http.createServer(app);
server.listen(PORT, '0.0.0.0', () => {
  console.log('');
  console.log('========================================');
  console.log('  振东科技中心局域网共享软件 v1.0.0');
  console.log('========================================');
  console.log('');
  console.log('  本机访问: http://localhost:' + PORT);
  
  const os = require('os');
  const interfaces = os.networkInterfaces();
  for (const name of Object.keys(interfaces)) {
    for (const iface of interfaces[name]) {
      if (iface.family === 'IPv4' && !iface.internal) {
        console.log('  局域网:   http://' + iface.address + ':' + PORT);
      }
    }
  }
  console.log('');
  console.log('  开发作者: @2026振东科技中心');
  console.log('  联系邮箱: czxscf@126.com');
  console.log('');
  console.log('========================================');
});
