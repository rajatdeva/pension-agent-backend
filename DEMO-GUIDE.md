# 🏦 Pension Agent Demo Guide

## For Wealth Advisors: Running the Demo on Your Laptop

This guide will help you set up and run the Pension Agent demo locally on your laptop for client presentations.

## 🎯 **Why Local Demo?**

- ✅ **Works offline** - no internet required during demo
- ✅ **Faster performance** - no network latency
- ✅ **No technical dependencies** on external services
- ✅ **Complete control** over the demo environment
- ✅ **Professional presentation** - always works when you need it

## 📋 **Prerequisites**

Your laptop needs:
- **Python 3.8+** (check with: `python3 --version`)
- **Git** (usually pre-installed on Mac/Linux)
- **Internet connection** (only for initial setup)

## 🚀 **One-Time Setup (5 minutes)**

1. **Download the setup script**:
   ```bash
   curl -O https://raw.githubusercontent.com/rajatdeva/pension-agent-backend/main/demo-setup.sh
   chmod +x demo-setup.sh
   ./demo-setup.sh
   ```

2. **Configure the frontend**:
   - Go to your [Lovable project settings](https://lovable.dev/project/settings)
   - Under "Secrets", update:
     ```
     VITE_API_BASE=http://localhost:8000
     ```
   - Click "Publish" to deploy the frontend

## 🎬 **Running the Demo**

### **Before Each Client Meeting:**

1. **Start the backend**:
   ```bash
   cd ~/pension-agent-demo/document-processing-app
   ./start-demo.sh
   ```
   
2. **Wait for startup message**: 
   ```
   🏃‍♂️ Backend starting at http://localhost:8000
   📚 API Documentation: http://localhost:8000/docs
   ❤️  Health Check: http://localhost:8000/health
   
   🛑 Press Ctrl+C to stop the backend
   ```

3. **Open the frontend** in your browser:
   - Go to your Lovable app URL (e.g., `https://pension-logic-forge.lovable.app`)
   - The app should now work perfectly with local backend

### **During the Demo:**
- The frontend runs in your browser (always fast and responsive)
- The backend runs on your laptop (no internet dependency)
- All calculations happen instantly
- No "loading" or "connection failed" messages

### **After the Demo:**
- Press `Ctrl+C` in the terminal to stop the backend
- Close the browser tab
- Your laptop returns to normal operation

## 🔧 **Troubleshooting**

### **"Command not found: python3"**
- **Mac**: Install from [python.org](https://python.org) or run: `brew install python3`
- **Windows**: Install from [python.org](https://python.org)

### **Frontend shows "Failed to fetch"**
1. Check that backend is running: visit `http://localhost:8000/health`
2. Ensure Lovable environment variable is set to: `http://localhost:8000`
3. Click "Publish" in Lovable after changing the environment variable

### **Backend won't start**
1. Re-run the setup: `./demo-setup.sh`
2. Check Python version: `python3 --version` (needs 3.8+)

## 📊 **Demo Flow Suggestions**

1. **Start with Plan Spec tab** - show the comprehensive plan details
2. **Move to Calculator tab** - input client scenario
3. **Show Benefit Factors tab** - explain the underlying calculations
4. **Highlight the precision** - quarter-year age factors, detailed rules

## 💡 **Pro Tips**

- **Practice the startup process** before important meetings
- **Keep a backup** of the setup files
- **The backend uses minimal resources** when running
- **Everything works offline** after initial setup

## 🔄 **Updating the Demo**

To get the latest features:
```bash
cd ~/pension-agent-demo/document-processing-app
git pull origin main
source .venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

**Questions?** Contact the development team for technical support.