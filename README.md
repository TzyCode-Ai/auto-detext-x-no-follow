Auto Detect X (Twitter) Non-Followback
A simple script to detect which accounts don’t follow you back on X (Twitter) using cookies (ct0 and auth_token).

🚀 Installation
# Clone the repository
git clone https://github.com/TzyCode-Ai/auto-detext-x-no-follow.git
cd auto-detext-x-no-follow

# Install dependencies
pip install -r requirements.txt

🔑 Configuration

- Log in to x.com in your browser.
- Open Inspect Element → Application → Cookies.
- Copy the values for:
ct0
auth_token

modify in .env.example > .env file in the project root and add:

CT0=your_ct0_here
AUTH_TOKEN=your_auth_token_here
USERNAME=target_username


Note: Never share your .env file. It contains sensitive account credentials.

▶️ Usage
python main.py


If successful, you’ll see:
A table of accounts that don’t follow back printed in the terminal.
Results automatically saved as a .csv file (e.g., non_followback_20250903_233625.csv).

📂 Output
All results are saved to .csv files.
Filename format: non_followback_YYYYMMDD_HHMMSS.csv.

⚠️ Disclaimer
This script does not use the official X (Twitter) API. Use responsibly.

Your requests may be limited if you run it too often.

Be careful with your cookies — leaking them may risk your account security.
