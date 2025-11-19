# LinkedIn Profile Finder - Setup Guide for Non-Technical Users

This guide will help you set up and use the LinkedIn Profile Finder on your computer.

---

## ⏱️ Quick Overview

**What you need:**
- Windows computer
- Google Chrome browser
- LinkedIn account
- 15 minutes for setup

**What it does:**
- Takes a CSV file with names and companies
- Automatically searches LinkedIn for each person
- Creates a new CSV file with LinkedIn profile URLs added

---

## 📋 Step 1: Install Prerequisites

### 1.1 Install Python

1. Go to https://www.python.org/downloads/
2. Click the big yellow **"Download Python 3.12.x"** button
3. Run the downloaded installer
4. **IMPORTANT:** Check the box that says **"Add Python to PATH"**
5. Click "Install Now"
6. Wait for installation to complete
7. Click "Close"

**Test it worked:**
1. Press `Windows Key + R`
2. Type `cmd` and press Enter
3. Type `python --version` and press Enter
4. You should see something like `Python 3.12.7`

### 1.2 Install Chrome (if you don't have it)

1. Go to https://www.google.com/chrome/
2. Download and install Chrome
3. Remember your Chrome version (you'll need it next):
   - Open Chrome
   - Click the three dots (⋮) in the top right
   - Click **Help** → **About Google Chrome**
   - Note the version number (e.g., "142.0.7444.175")

### 1.3 Install ChromeDriver

1. Go to https://googlechromelabs.github.io/chrome-for-testing/
2. Find the **ChromeDriver** row that matches your Chrome version
3. Click the **win64** link to download
4. The download will be a ZIP file
5. Extract the ZIP file
6. Inside, you'll find a folder with `chromedriver.exe`
7. Move `chromedriver.exe` to `C:\chromedriver\chromedriver.exe`
   - Create the `C:\chromedriver` folder if it doesn't exist

---

## 📦 Step 2: Get the LinkedIn Finder Tool

### Option A: If you have the files already

1. Copy the `linkedin-profile-finder` folder to your computer
2. Place it somewhere easy to find (like your Desktop)

### Option B: Download from source

1. Download the ZIP file containing the tool
2. Extract it to your Desktop
3. You should have a folder called `linkedin-profile-finder`

---

## 🔧 Step 3: Install Required Packages

1. Open the `linkedin-profile-finder` folder
2. Hold `Shift` and **Right-click** in the empty space
3. Select **"Open PowerShell window here"** (or "Open Command Prompt here")
4. Type this command and press Enter:
   ```
   pip install selenium
   ```
5. Wait for it to finish (you'll see "Successfully installed selenium")

---

## 🔑 Step 4: Get Your LinkedIn Cookie

This is the most important step! The cookie proves to LinkedIn that you're logged in.

**Step-by-step:**

1. **Open Chrome** and go to https://www.linkedin.com
2. **Login** to your LinkedIn account
3. **Press F12** on your keyboard (this opens Developer Tools)
4. Click the **"Application"** tab at the top
   - If you don't see it, click the **>>** button to find it
5. In the left sidebar, expand **"Cookies"**
6. Click on **"https://www.linkedin.com"**
7. In the table, find the row where **Name** is **"li_at"**
8. Double-click the **Value** column for that row
9. Press `Ctrl+C` to copy it (it's a long string of letters and numbers)
10. Keep this copied - you'll need it in the next step!

---

## ⚙️ Step 5: Configure the Tool

1. Open the `linkedin-profile-finder` folder
2. Right-click on `linkedin_finder.py`
3. Select **"Edit with Notepad"** (or any text editor)
4. Find this line near the top:
   ```python
   LINKEDIN_COOKIE = "YOUR_COOKIE_HERE"
   ```
5. Delete `YOUR_COOKIE_HERE` (keep the quotes!)
6. Paste your cookie between the quotes:
   ```python
   LINKEDIN_COOKIE = "AQEDARcB-8MBpnt..."
   ```
7. **Save the file** (Ctrl+S)
8. Close Notepad

---

## 🚀 Step 6: Run the Tool

### Quick Method (Drag and Drop):

1. Open the `linkedin-profile-finder` folder
2. Drag your CSV file and drop it onto `RUN.bat`
3. A window will open showing the progress
4. Wait for it to finish
5. Look for the output file (same name with `_with_linkedin` added)

### Command Line Method:

1. Open the `linkedin-profile-finder` folder
2. Hold `Shift` and **Right-click** in empty space
3. Select **"Open PowerShell window here"**
4. Type:
   ```
   python linkedin_finder.py your_file.csv
   ```
   (Replace `your_file.csv` with your actual filename)
5. Press Enter
6. Wait for it to finish

---

## 📊 Understanding the Output

**Input CSV:**
```csv
(Your original CSV with columns BB, BC, BD containing first name, last name, company)
```

**Output CSV:**
```csv
name,company,role,linkedin_url
John Doe,Microsoft,,https://www.linkedin.com/in/johndoe
Jane Smith,Google,,NOT_FOUND
```

- `name`: Combined first and last name
- `company`: Company name from your CSV
- `role`: (Empty for now)
- `linkedin_url`: Found profile URL or "NOT_FOUND"

---

## ❓ Troubleshooting

### "Python is not recognized..."
- You didn't check "Add Python to PATH" during installation
- **Fix:** Uninstall Python, reinstall, and check the box

### "ChromeDriver not found..."
- ChromeDriver isn't in C:\chromedriver\
- **Fix:** Check that `chromedriver.exe` is at `C:\chromedriver\chromedriver.exe`

### "LinkedIn cookie not configured..."
- You didn't update the cookie in Step 5
- **Fix:** Follow Step 4 and 5 again carefully

### "Cookie expired" or "Authentication failed..."
- Your LinkedIn cookie expired (they last about 30 days)
- **Fix:** Get a fresh cookie (repeat Step 4)

### Not finding many profiles
- LinkedIn has rate limits
- **Fix:** The tool automatically waits 2 seconds between searches. If you get errors, try again later

### The tool is slow
- This is normal! It needs to load each LinkedIn search page
- Expect about 5-10 seconds per person

---

## 🔄 Updating Your Cookie (Monthly)

LinkedIn cookies expire about once a month. When they do:

1. Follow **Step 4** to get a new cookie
2. Follow **Step 5** to update the tool
3. Run the tool again

---

## 💡 Tips

- **Test first:** Try with a small CSV file (5-10 rows) to make sure everything works
- **Save progress:** The tool saves after each person, so you can stop and resume anytime
- **Don't run too often:** LinkedIn may temporarily block you if you search too much
- **Check results:** Not everyone has a LinkedIn profile or has it set to public

---

## 📞 Need Help?

If you get stuck:

1. Check the error message carefully
2. Refer to the Troubleshooting section above
3. Make sure all steps were followed exactly
4. Try restarting your computer and trying again
5. Ask your IT person or the person who sent you this tool

---

## 🎯 Quick Reference Card

**To run the tool:**
```
1. Get fresh LinkedIn cookie (once a month)
2. Update linkedin_finder.py with cookie
3. Run: python linkedin_finder.py your_file.csv
4. Wait for completion
5. Check the _with_linkedin.csv output file
```

**File locations:**
- Tool: `C:\Users\YourName\Desktop\linkedin-profile-finder\`
- ChromeDriver: `C:\chromedriver\chromedriver.exe`
- Your CSV files: Anywhere (Desktop is easiest)

---

Good luck! 🍀
