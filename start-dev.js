
const { spawn } = require('child_process');
const path = require('path');

console.log('Starting API and Docs servers using batch files...');

// Start both servers using the batch file that handles paths with spaces properly
const bothProcess = spawn('cmd', ['/c', 'start-both.bat'], {
  stdio: 'inherit',
  cwd: __dirname
});

// Handle process exit
bothProcess.on('close', (code) => {
  console.log(`Start-both process exited with code ${code}`);
});

