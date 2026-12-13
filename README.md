# Grade 10 General Knowledge Quiz

A 20-question Streamlit quiz covering five subject areas:
- Mathematics (4 questions)
- Science (4 questions)
- English (4 questions)
- Filipino (4 questions)
- ICT (4 questions)

Question order and answer choices are randomized for each new attempt. Scores are saved to Supabase, with a shared leaderboard, per-question correctness statistics, and a PIN-protected records page.

## Files
- `app.py` — Streamlit quiz application
- `requirements.txt` — Python dependencies
- `supabase_setup.sql` — creates the database tables
- `README.md` — setup instructions

## Setup
1. Create a GitHub repository and upload all four files.
2. Create a Supabase project.
3. In Supabase SQL Editor, run the full contents of `supabase_setup.sql`.
4. Deploy the GitHub repository at https://share.streamlit.io.
5. In Streamlit app settings, add these secrets:

```toml
SUPABASE_URL = "YOUR_PROJECT_URL"
SUPABASE_SERVICE_ROLE_KEY = "YOUR_SUPABASE_SERVICE_ROLE_KEY"
ADMIN_PIN = "YOUR_PRIVATE_ADMIN_PIN"
```

6. Deploy or reboot the app. Share the Streamlit app URL with participants.

Keep the Supabase service-role key and admin PIN private. Never commit them to GitHub.
