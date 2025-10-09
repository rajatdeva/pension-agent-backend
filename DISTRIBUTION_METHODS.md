# 📧 Distribution Methods for Wealth Advisors

## Gmail/Email Blocking Issues

Gmail blocks ZIP files containing executable scripts (`.sh` and `.bat` files) for security reasons. Here are several alternative ways to get the demo package to wealth advisors:

---

## 🔗 **Method 1: GitHub Direct Download (Recommended)**

**Send this to the wealth advisor:**

> **"Download the complete demo package here:"**
> 
> https://github.com/rajatdeva/pension-agent-backend/archive/refs/heads/main.zip
> 
> **Instructions:**
> 1. Click the link to download
> 2. Unzip the downloaded file
> 3. Open the folder and run `demo-setup.sh` (Mac) or `demo-setup.bat` (Windows)
> 
> **Complete guide:** https://github.com/rajatdeva/pension-agent-backend/blob/main/WEALTH_ADVISOR_DEMO_PACKAGE.md

---

## 🌐 **Method 2: One-Command Setup (Mac/Linux)**

**Send this to Mac/Linux users:**

> **"Copy and paste this one command into Terminal:"**
> 
> ```bash
> curl -fsSL https://raw.githubusercontent.com/rajatdeva/pension-agent-backend/main/demo-setup.sh | bash
> ```
> 
> **That's it!** This downloads and sets up everything automatically.

---

## 📋 **Method 3: Manual Instructions**

**Send this step-by-step guide:**

> **"Manual Setup (works on all systems):"**
> 
> 1. **Download files:** Go to https://github.com/rajatdeva/pension-agent-backend
> 2. **Click green "Code" button** → "Download ZIP"
> 3. **Unzip** the downloaded file
> 4. **Open Terminal** (Mac) or **Command Prompt** (Windows)
> 5. **Navigate to folder:** `cd ~/Downloads/pension-agent-backend-main`
> 6. **Run setup:**
>    - **Mac/Linux:** `chmod +x demo-setup.sh && ./demo-setup.sh`
>    - **Windows:** Double-click `demo-setup.bat`

---

## 📱 **Method 4: Cloud Drive Sharing**

**Upload to cloud storage and share:**

1. **Create safe package** (without executable extensions)
2. **Upload to Google Drive/Dropbox/OneDrive** 
3. **Share link** with wealth advisor

### **Create Email-Safe Package:**

```bash
# Create a new package without .sh/.bat extensions
mkdir pension-agent-demo-safe
cp demo-setup.sh pension-agent-demo-safe/demo-setup.txt
cp demo-setup.bat pension-agent-demo-safe/demo-setup-windows.txt
cp start-demo.sh pension-agent-demo-safe/start-demo.txt
cp WEALTH_ADVISOR_DEMO_PACKAGE.md pension-agent-demo-safe/
cp DEMO_CHEAT_SHEET.md pension-agent-demo-safe/
cp requirements.txt pension-agent-demo-safe/

# Add instruction file
cat > pension-agent-demo-safe/SETUP_INSTRUCTIONS.md << 'EOF'
# Setup Instructions

## Mac/Linux:
1. Rename demo-setup.txt to demo-setup.sh
2. Run: chmod +x demo-setup.sh && ./demo-setup.sh

## Windows:
1. Rename demo-setup-windows.txt to demo-setup.bat
2. Double-click demo-setup.bat

## After Setup:
1. Rename start-demo.txt to start-demo.sh (Mac) or start-demo.bat (Windows)
2. Run before each demo
3. Open: https://pension-logic-forge.lovable.app
EOF

zip -r pension-agent-demo-safe.zip pension-agent-demo-safe/
```

---

## 💌 **Method 5: Email-Friendly Instructions**

**Send this in the email body (no attachments):**

> **Subject: CalPERS Demo Tool Setup - No Download Required**
> 
> Hi [Name],
> 
> Here's how to set up the CalPERS calculation tool on your laptop:
> 
> **Step 1: Download**
> Go to: https://github.com/rajatdeva/pension-agent-backend
> Click "Code" → "Download ZIP"
> 
> **Step 2: Setup (Mac)**
> 1. Open Terminal
> 2. Run: `curl -fsSL https://raw.githubusercontent.com/rajatdeva/pension-agent-backend/main/demo-setup.sh | bash`
> 
> **Step 2: Setup (Windows)**
> 1. Unzip the downloaded file
> 2. Double-click `demo-setup.bat`
> 
> **Step 3: Demo**
> - Run `start-demo.sh` (Mac) or `start-demo.bat` (Windows)
> - Open: https://pension-logic-forge.lovable.app
> 
> **Questions?** Reply and I'll walk you through it.
> 
> Complete guide: https://github.com/rajatdeva/pension-agent-backend/blob/main/WEALTH_ADVISOR_DEMO_PACKAGE.md

---

## 🎯 **Recommended Approach**

**For tech-savvy advisors:**
- Send Method 2 (one-command setup)

**For most advisors:**
- Send Method 1 (GitHub download link)

**For less technical advisors:**
- Send Method 5 (email instructions) + offer phone setup call

**For enterprise distribution:**
- Use Method 4 (cloud drive sharing)

---

## 📞 **Phone Setup Support**

**Offer this service:**

> *"If you'd prefer, I can walk you through the 5-minute setup on a quick phone call. It's very straightforward, but I'm happy to guide you through it to make sure everything works perfectly for your first client demo."*

This positions you as supportive and ensures they get set up correctly.

---

**The key is making it as easy as possible while working around email security restrictions!** 🚀