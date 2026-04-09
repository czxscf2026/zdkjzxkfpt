const { app, BrowserWindow, Menu, Tray, shell } = require('electron');
const path = require('path');
const { spawn } = require('child_process');

let mainWindow = null;
let serverProcess = null;
let tray = null;

const PORT = 3000;

console.log('Electron app starting...');
console.log('app.whenReady:', typeof app.whenReady);

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    minWidth: 800,
    minHeight: 600,
    icon: path.join(__dirname, 'public', 'icon256.png'),
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true
    },
    title: '振东科技中心局域网共享软件'
  });

  mainWindow.loadURL(`http://localhost:${PORT}`);

  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    shell.openExternal(url);
    return { action: 'deny' };
  });

  mainWindow.on('close', (event) => {
    if (!app.isQuitting) {
      event.preventDefault();
      mainWindow.hide();
    }
  });

  mainWindow.on('closed', () => {
    mainWindow = null;
  });
}

function startServer() {
  return new Promise((resolve, reject) => {
    const serverPath = path.join(__dirname, 'server.js');
    console.log('Starting server:', serverPath);
    
    serverProcess = spawn(process.execPath, [serverPath], {
      cwd: __dirname,
      env: { ...process.env, PORT: PORT },
      stdio: ['ignore', 'pipe', 'pipe']
    });

    serverProcess.stdout.on('data', (data) => {
      console.log(`[Server] ${data}`);
    });

    serverProcess.stderr.on('data', (data) => {
      console.error(`[Server Error] ${data}`);
    });

    serverProcess.on('error', (err) => {
      console.error('Failed to start server:', err);
      reject(err);
    });

    setTimeout(resolve, 2000);
  });
}

function createTray() {
  tray = new Tray(path.join(__dirname, 'public', 'icon256.png'));
  
  const contextMenu = Menu.buildFromTemplate([
    { label: '显示主窗口', click: () => { if (mainWindow) mainWindow.show(); } },
    { label: '在浏览器中打开', click: () => { shell.openExternal(`http://localhost:${PORT}`); } },
    { type: 'separator' },
    { label: '退出', click: () => { app.isQuitting = true; app.quit(); } }
  ]);

  tray.setToolTip('振东科技中心局域网共享软件');
  tray.setContextMenu(contextMenu);
}

// Use app.on('ready') instead of app.whenReady() for compatibility
app.on('ready', async () => {
  try {
    console.log('App ready, starting server...');
    await startServer();
    console.log('Server started, creating window...');
    
    createWindow();
    createTray();
    console.log('Window created');
  } catch (err) {
    console.error('Failed to start:', err);
    app.quit();
  }
});

app.on('window-all-closed', () => {
  // Keep running in tray
});

app.on('before-quit', () => {
  if (serverProcess) {
    serverProcess.kill();
  }
});
