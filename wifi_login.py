import requests
import subprocess
import sys

# ── CONFIG ──────────────────────────────────────────
LOGIN_URL   = "http://phc.prontonetworks.com/cgi-bin/authlogin?URI=http://example.com"
CHECK_URL   = "http://connectivitycheck.gstatic.com/generate_204"

CREDENTIALS = {
    "userId":       "Your username",       # your registration number
    "password":     "Your password",         # your password
    "serviceName":  "ProntoAuthentication",
}
# ────────────────────────────────────────────────────

def is_connected():
    try:
        r = requests.get(CHECK_URL, timeout=5, allow_redirects=False)
        print(f"Connectivity check status: {r.status_code}")
        return r.status_code == 204
    except Exception as e:
        print(f"Connectivity check failed: {e}")
        return False

def login():
    try:
        s = requests.Session()
        print("Loading login page...")
        s.get(
            "http://phc.prontonetworks.com/cgi-bin/authlogin?URI=http://www.msftconnecttest.com/redirect",
            timeout=10
        )
        print("Posting credentials...")
        resp = s.post(LOGIN_URL, data=CREDENTIALS, timeout=10)
        print(f"Login response status: {resp.status_code}")
        print(f"Login response body: {resp.text[:500]}")
        return resp
    except Exception as e:
        print(f"Login error: {e}")

def main():
    print("Checking internet connection...")

    if is_connected():
        print("✅ Already connected to internet — exiting.")
        sys.exit(0)

    print("❌ Not connected. Attempting login...")
    login()

    print("Rechecking connection...")
    if is_connected():
        print("✅ Login successful! Internet is working.")
    else:
        print("❌ Still not connected. Check credentials or form fields.")

if __name__ == "__main__":
    main()
    input("\nPress Enter to close...")  # keeps window open to read output
