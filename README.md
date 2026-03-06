# Daily MS Opportunity Search Agent

This repository contains an AI agent that automatically searches for MS opportunities and emails you the results daily.

## Setup Instructions

To run this completely free of cost automatically every day, follow these steps to deploy to GitHub:

### 1. Push Code to GitHub
1. Create a new public or private repository on your GitHub account.
2. Upload all the files in this folder (`agent.py`, `requirements.txt`, and the `.github` folder) to your new repository.

### 2. Configure Email Credentials (GitHub Secrets)
The script needs an email address to send *from*. We recommend using a Gmail account with an "App Password".

1. **Generate an App Password (if using Gmail):**
   - Go to your Google Account Settings -> Security -> 2-Step Verification.
   - At the bottom, click "App passwords".
   - Create a new app password (name it "GitHub Actions MS Agent" or similar) and copy the 16-character password.
2. **Add Secrets to GitHub:**
   - In your newly created GitHub repository, click on **Settings**.
   - On the left sidebar, navigate to **Secrets and variables** -> **Actions**.
   - Click **New repository secret**.
   - Add a secret named `SENDER_EMAIL`. Its value should be the Gmail address you used.
   - Click **New repository secret** again.
   - Add a secret named `SENDER_PASSWORD`. Its value should be the 16-character App Password.

### 3. Run the Action Manually (Optional)
The agent is scheduled to run every day at midnight (00:00 UTC).
If you want to test it immediately:
1. Go to the **Actions** tab in your GitHub repository.
2. You might need to click a green button saying "I understand my workflows, go ahead and enable them" if prompted.
3. Click on **Daily MS Opportunity Agent** on the left.
4. Click **Run workflow** on the right side.
5. In a minute or two, check your email (`imtiajiqbal.ruet@gmail.com`) for the Excel file!
