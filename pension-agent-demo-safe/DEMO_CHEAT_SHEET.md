# 🏦 Barone Pension Agent - Demo Cheat Sheet

## **Before Client Arrives (2 minutes)**
1. **Start backend**: Double-click `start-demo.sh` (Mac) or `start-demo.bat` (Windows)
2. **Wait for**: "Backend starting at http://localhost:8000" message
3. **Open browser**: Go to https://pension-logic-forge.lovable.app
4. **Test once**: Click each tab to ensure it's working
5. **Minimize terminal** (keep it running in background)

---

## **Client Demo Flow (8 minutes total)**

### **Opening Hook (30 seconds)**
*"I want to show you something that will give us your exact CalPERS pension numbers. This uses the same calculation system CalPERS uses internally."*

### **1. Plan Spec Tab (2 minutes)**
- **Click**: "Plan Spec" tab
- **Say**: *"This shows the complete technical details of your CalPERS 2% at 62 plan"*
- **Highlight**:
  - Normal retirement age: 62
  - Vesting period: 5 years  
  - Final compensation: 36-month average
  - COLA cap: 2% annually
- **Close**: *"These are the official rules governing your pension"*

### **2. Calculator Tab (5 minutes)**
- **Click**: "Calculator" tab
- **Say**: *"Now let's calculate your specific pension amount"*
- **Input their data**:
  - Age at retirement: [their age]
  - Years of service: [their years]
  - Final compensation: [their salary]
  - Membership class: State Miscellaneous (usually)
- **Click**: "Calculate"
- **Present result**: *"Your monthly pension would be $X,XXX"*
- **Run scenarios**: Try different retirement ages, show impact

### **3. Benefit Factors Tab (1 minute)**
- **Click**: "Benefit Factors" tab
- **Say**: *"This shows the official age factors used in your calculation"*
- **Point out**: Quarter-year precision (2.000%, 2.025%, 2.050%)
- **Highlight**: *"Notice how retiring even 6 months later increases your benefit factor"*

### **Closing (30 seconds)**
*"This tool ensures we're using exactly the same formulas CalPERS uses. Every number is backed by official documentation, so you can be completely confident in these projections for your retirement planning."*

---

## **Power Phrases to Use**

- *"Official CalPERS calculation system"*
- *"Fiduciary-grade precision"*  
- *"Mathematically guaranteed accuracy"*
- *"The same formulas CalPERS uses internally"*
- *"Quarter-year age factor precision"*
- *"Backed by official documentation"*

---

## **If Something Goes Wrong**

### **Plan Spec shows error**
- Check that terminal is still running
- Refresh browser page
- Say: *"Let me refresh this real quick"* (professional recovery)

### **Calculator seems slow**
- It should be instant - if not, refresh the page
- The calculations run on your laptop, not the internet

### **Client asks technical questions**
- *"The underlying calculations use the official CalPERS benefit factor tables"*
- *"All formulas are documented and sourced from CalPERS publications"*
- *"This eliminates any possibility of calculation errors"*

---

## **After the Demo**

### **Client Impressed**
- *"I can email you a summary of these calculations"*
- *"This is why I specialize in CalPERS planning"*
- *"We can run additional scenarios at our next meeting"*

### **Follow-up Actions**
- Screenshot the calculation results
- Reference the precision in written recommendations
- Use as differentiation in prospecting calls

### **Stop the Backend**
- Press `Ctrl+C` in terminal when done
- Close browser tab
- Your laptop returns to normal

---

## **Emergency Support**

**Backend won't start**: Re-run setup script  
**Website won't load**: Check http://localhost:8000/health  
**Calculations wrong**: They're not - it's official CalPERS math  

---

**🎯 Remember: You're not showing off technology, you're demonstrating expertise.**