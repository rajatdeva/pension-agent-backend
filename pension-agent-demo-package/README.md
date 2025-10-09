# 🏦 Pension Agent Demo Package for Wealth Advisors

## Complete Demo Setup (15 minutes one-time setup)

This package allows any wealth advisor to run the Pension Agent demo on their own laptop for client presentations.

## 🎯 **Demo Benefits**
- ✅ **Works offline** - no internet required during client meetings  
- ✅ **Professional presentation** - fast, reliable, always works
- ✅ **Complete control** - no dependency on external services
- ✅ **Instant calculations** - no network delays or loading screens

---

## 📋 **Prerequisites (Check First)**

Your laptop needs:
1. **Mac or Windows laptop** (Linux also works)
2. **Python 3.8+** installed
3. **Internet connection** (only for initial setup)

### **Check if you have Python:**
- **Mac**: Open Terminal and type: `python3 --version`
- **Windows**: Open Command Prompt and type: `python --version`
- Should show version 3.8 or higher

### **If Python is missing:**
- **Mac**: Download from [python.org](https://python.org) or install via: `brew install python3`
- **Windows**: Download from [python.org](https://python.org)

---

## 🚀 **Setup Methods (Choose One)**

### **Method 1: Automated Setup (Recommended)**

**Step 1: Download and run setup**
```bash
# Mac/Linux - Copy and paste into Terminal:
curl -fsSL https://raw.githubusercontent.com/rajatdeva/pension-agent-backend/main/demo-setup.sh | bash

# Windows - Download and run:
# Go to: https://github.com/rajatdeva/pension-agent-backend/blob/main/demo-setup.sh
# Download the file and run in Git Bash or WSL
```

**Step 2: That's it!** The script will:
- Create a demo folder in your home directory
- Download all necessary files
- Set up the Python environment
- Install all dependencies

### **Method 2: Manual Setup (If automated fails)**

1. **Create demo folder:**
   ```bash
   mkdir ~/pension-agent-demo
   cd ~/pension-agent-demo
   ```

2. **Download the backend:**
   ```bash
   git clone https://github.com/rajatdeva/pension-agent-backend.git
   cd pension-agent-backend
   ```

3. **Set up Python environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

---

## 🎬 **Running the Demo**

### **Before Each Client Meeting (2 minutes):**

1. **Start the backend:**
   ```bash
   cd ~/pension-agent-demo/pension-agent-backend
   ./start-demo.sh
   ```
   
   **Windows users:**
   ```bash
   cd ~/pension-agent-demo/pension-agent-backend
   .venv/Scripts/activate
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```

2. **Wait for this message:**
   ```
   🏃‍♂️ Backend starting at http://localhost:8000
   📚 API Documentation: http://localhost:8000/docs
   ❤️  Health Check: http://localhost:8000/health
   
   🛑 Press Ctrl+C to stop the backend
   ```

3. **Open the frontend:**
   - Go to: **https://pension-logic-forge.lovable.app**
   - All features should now work perfectly!

### **During the Demo:**
- **Fast performance** - everything runs locally
- **No internet dependency** - works even with WiFi issues
- **Professional experience** - no loading delays or errors

### **After the Demo:**
- Press `Ctrl+C` in the terminal to stop the backend
- Close the browser tab
- Your laptop is back to normal

---

## 📊 **Demo Script & Flow**

### **Opening (30 seconds)**
*"I'd like to show you our new Pension Agent tool that provides precise CalPERS calculations for your retirement planning."*

### **Plan Spec Tab (2 minutes)**
- Click **"Plan Spec"** tab
- *"This shows the complete technical specification for the CalPERS 2% at 62 plan"*
- Highlight key details:
  - Normal retirement age: 62
  - Vesting period: 5 years
  - Final compensation period: 36 months
  - COLA cap: 2% annually

### **Calculator Tab (5 minutes)**
- Click **"Calculator"** tab
- Enter client's information:
  - **Age at Retirement**: 62
  - **Years of Service**: 20
  - **Final Compensation**: $120,000
  - **Membership Class**: State Miscellaneous
- Click **"Calculate"**
- *"As you can see, the calculation is instant and precise"*
- Show the detailed breakdown

### **Benefit Factors Tab (2 minutes)**
- Click **"Benefit Factors"** tab
- *"This shows the underlying age factors used in calculations"*
- Demonstrate quarter-year precision
- *"Notice how the factors increase incrementally - this precision matters for accurate projections"*

### **Closing (1 minute)**
*"This tool eliminates calculation errors and provides the detailed documentation needed for fiduciary compliance. It's designed specifically for wealth advisors working with CalPERS participants."*

---

## 🔧 **Troubleshooting**

### **"Command not found: python3"**
- Install Python from [python.org](https://python.org)
- Restart your terminal/command prompt

### **"Port already in use" error**
- Another program is using port 8000
- Either:
  - Stop other programs using port 8000, or
  - Use a different port: `uvicorn app.main:app --host 0.0.0.0 --port 8001`
  - Then use: `http://localhost:8001` in your browser

### **Frontend shows "Failed to fetch"**
1. Ensure backend is running: visit `http://localhost:8000/health`
2. Should show: `{"status": "healthy", "service": "document-processing-api"}`
3. If not working, restart the backend

### **Calculations seem wrong**
- The demo uses real CalPERS formulas and benefit factors
- All calculations are mathematically accurate
- Factors come from official CalPERS documentation

---

## 💡 **Pro Tips**

1. **Practice the demo flow** before important client meetings
2. **Test the setup** a day before your presentation
3. **Keep the terminal window minimized** during client presentation
4. **The backend uses minimal laptop resources** - won't slow down other applications
5. **Everything works offline** after initial setup

---

## 🔄 **Updating the Demo**

To get the latest features and improvements:
```bash
cd ~/pension-agent-demo/pension-agent-backend
git pull origin main
source .venv/bin/activate
pip install -r requirements.txt --upgrade
```

---

## 📞 **Support**

- **Technical Issues**: Contact the development team
- **Demo Questions**: Reference this guide
- **Client Questions**: The tool provides fiduciary-grade calculations with full documentation

---

**Ready to transform your CalPERS client presentations!** 🚀