# The real SitDownSociety, first slice

Everything else in this repository is the mock-up. This folder, `functions/api/app/` and `server/` are real: people, invitations and tables are kept in a database, and emails are sent.

What it does

- **Invitation**: the owner makes a link (`/app/join?i=…`), one per friend, or has it sent by email.
- **Sign-up** (`/app/join`): email, then name, photo, city and topics. An email with a link confirms the address; the link has to be opened before the first chair is saved or the first table joined.
- **Members' side** (`/app/`): the top bar and the phone bottom bar of the mock-up. Tables (phone list, cards on a wide screen; save a chair, join when the door opens 10 minutes before; any member can host, three waiting at most), People (`#people`, the real members), a profile for each member (`#p=`), search in tables and members. Conversations, Chats and Notifications are there in the mock-up's look and empty until they are real. Following is not built.
- **The owner** also sees, at the foot of People: invite a friend, members, and can remove any table or name another member as host.
- **Real video table**: a member sits down under their account name; only the table's host can take the Host seat (`functions/api/video-token.js`).

These pages open without the site password. A member who follows a link into the mock-up is brought back to `/app/`.

Files

- `server/account.js`: database, sessions, emails (shared). The letters use the design of the sample emails in `emails/templates/`; their logo is `app/logo-email.png`.
- `functions/api/app/[[path]].js`: the service behind the pages.
- `app/join.html`: built by `python3 app/build.py` from the mock-up's sign-up page, so the screens stay the ones designed there. Run it again after that page changes. `app/join.js` makes it real.
- `app/index.html`, `app.js`, `app.css`, `tables.js`, `terms.html`.

Set up in Cloudflare (nothing secret is in this repository)

1. Storage & Databases > D1 SQL Database > Create. Name: `sitdownsociety`.
2. Workers & Pages > the site's project > Settings > Bindings > Add > D1 database. Variable name `DB`, database `sitdownsociety`.
3. Same Settings page > Variables and Secrets > Add:
   - `ADMIN_EMAIL` (text): the owner's email address.
   - `RESEND_API_KEY` (secret): from resend.com > API Keys, after the domain `sitdownsociety.com` is added and verified under Domains.
   - `MAIL_FROM` (text, optional): default `SitDownSociety <hello@sitdownsociety.com>`.
4. Deployments > the latest one > Retry deployment, so the settings take effect.
5. Open `/api/app/setup`: it says which piece is still missing. Then open `/app/`, type the owner's address and follow the link in the email.

The tables of the database are made by the code the first time it runs.

## Table reminders

Thirty minutes before a table its host and everyone with a chair get one email and one line on the bell
(`remind()` in `server/account.js`). Nothing in Cloudflare Pages runs on a timer, so the timer is
`.github/workflows/table-reminders.yml`: every five minutes it opens `/api/app/tick`, which sends what is due.
Every visit to the members' pages does the same look in passing. A table is reminded once (`tbls.reminded_at`).
GitHub can be a few minutes late, and it switches timers off in a repository with no activity for 60 days:
turn it back on under Actions > Table reminders.

GitHub's timer proved unreliable (one run in sixteen hours on the first day), so the steady timer is a small
Cloudflare Worker, `reminders-timer/worker.js`, made by hand in the dashboard: Workers & Pages > Create >
Worker, paste the file, deploy, then Settings > Trigger Events > Cron Trigger `*/5 * * * *`. It holds no keys.
The GitHub workflow stays as a second, slower look.
