# VIT WiFi Auto-Connect

Automatically logs into VIT's captive WiFi portal (Pronto Networks) so you don't have to open a browser and enter credentials every time you connect.

## How It Works

1. Checks if you already have internet access (via Google's connectivity check endpoint)
2. If not connected, sends your credentials to the captive portal login page
3. Verifies the login was successful

## Prerequisites

- Python 3.x installed on your system
- `requests` library

```bash
pip install requests
```

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/VIT-WIFI-AUTOCONNECT.git
   cd VIT-WIFI-AUTOCONNECT
   ```

2. **Edit `wifi_login.py` and add your credentials**

   Open the file and replace the placeholder values:

   ```python
   CREDENTIALS = {
       "userId":       "your_registration_number",
       "password":     "your_password",
       "serviceName":  "ProntoAuthentication",
   }
   ```

3. **Run manually**

   ```bash
   python wifi_login.py
   ```

## Auto-Run on WiFi Connect (Windows)

You can set up a Windows Scheduled Task that triggers the script automatically whenever your laptop connects to a network.

Run the following command in **Command Prompt (Admin)**:

```cmd
schtasks /create ^
  /tn "CollegeWiFiLogin" ^
  /tr "\"C:\Path\To\python.exe\" \"C:\Path\To\wifi_login.py\"" ^
  /sc onevent ^
  /ec "Microsoft-Windows-NetworkProfile/Operational" ^
  /mo "*[System[Provider[@Name='Microsoft-Windows-NetworkProfile'] and EventID=10000]]" ^
  /rl highest ^
  /ru "%USERNAME%" ^
  /it /f
```

**Replace the paths** with your actual Python and script locations. To find your Python path:

```cmd
where python
```

### What this does

| Flag | Purpose |
|------|---------|
| `/tn` | Task name |
| `/tr` | Command to run (python + script path) |
| `/sc onevent` | Trigger on a Windows event |
| `/ec` | Event log channel to monitor |
| `/mo` | Event filter (EventID 10000 = network connected) |
| `/rl highest` | Run with highest privileges |
| `/it` | Run only when user is logged in |
| `/f` | Overwrite if task already exists |

### Remove the scheduled task

```cmd
schtasks /delete /tn "CollegeWiFiLogin" /f
```

## Notes

- This works specifically for VIT's Pronto Networks captive portal
- Your credentials are stored in plain text in the script -- don't push them to a public repo
- The script exits silently if you're already connected, so running it repeatedly is safe
