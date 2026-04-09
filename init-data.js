const fs = require('fs');
const path = require('path');

const dbPath = path.join(__dirname, 'data', 'db.json');

const initialData = {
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

fs.writeFileSync(dbPath, JSON.stringify(initialData, null, 2), 'utf8');
console.log('Data initialized');