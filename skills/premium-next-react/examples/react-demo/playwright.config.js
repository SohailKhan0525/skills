const { defineConfig } = require('@playwright/test')
module.exports = defineConfig({
 webServer:{command:'npm run dev -- --host 127.0.0.1',url:'http://127.0.0.1:5173',reuseExistingServer:false},
 use:{baseURL:'http://127.0.0.1:5173',
 launchOptions:process.env.CHROMIUM_EXECUTABLE?{executablePath:process.env.CHROMIUM_EXECUTABLE,args:['--no-sandbox']}:{}}
})
