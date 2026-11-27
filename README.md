# M3 Studio · by Eng. Mina Mounir

Customer messages inbox for all of Mina's apps: https://minammicheal-web.github.io

- `index.html` — the inbox (Google sign-in, complaints and suggestions with voice and photos, status, WhatsApp/email reply with the latest release link and What's new). Open with `?demo` to see it with sample data.
- `firestore.rules` — paste into Firebase → Firestore → Rules (only the owner's Google account can read).
- `m3fb/` — the in-app support module: `m3fb.html` (one block before `</head>` in every app, plus `window.M3FB_CFG`), `M3Feedback.java` (bridge `window.M3`: http, voice recording, app info) and `install.py`.
