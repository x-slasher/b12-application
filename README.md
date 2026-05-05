# B12 Job Application

This repository contains the automated application submission for the [Software Engineer role at B12](https://www.b12.io).

---

## 🗂 Project Structure

```
b12-application/
├── apply.py                        # Submission script
├── .github/
│   └── workflows/
│       └── apply.yml               # GitHub Actions workflow
└── README.md
```

---

## 🚀 How to Submit

### Step 1 — Create a GitHub repository

Create a **new public repository** on GitHub (e.g. `b12-application`) and push all files from this project into it, maintaining the folder structure above.

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/<your-username>/b12-application.git
git push -u origin main
```

### Step 2 — Run the GitHub Action

1. Go to your repository on GitHub
2. Click the **Actions** tab
3. Click **"B12 Job Application Submission"** in the left sidebar
4. Click **"Run workflow"** → **"Run workflow"**

### Step 3 — Grab your receipt

1. Click into the running (or completed) workflow
2. Open the **"Submit application to B12"** step
3. Copy the **receipt** printed in the logs — it looks like:
   ```
   ✅ Submission successful!
      Receipt: your-unique-receipt-here
   ```

### Step 4 — Submit the receipt

Paste the receipt into B12's application form to complete your submission.

---

## ⚙️ How it works

- `apply.py` builds a canonicalized JSON payload (compact separators, alphabetically sorted keys)
- Signs it using HMAC-SHA256 with the provided signing secret
- POSTs to `https://b12.io/apply/submission` with the `X-Signature-256` header
- The `REPOSITORY_LINK` and `ACTION_RUN_LINK` environment variables are injected automatically by GitHub Actions — no manual input needed

---

## 👤 Applicant Details

| Field | Value |
|---|---|
| Name | Nayeem Hasan |
| Email | nayeem.hasanewu@gmail.com |
| Resume | https://www.linkedin.com/in/nayeem-hasan/ |
