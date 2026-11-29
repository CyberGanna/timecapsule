# Real video test (LiveKit)

`video-test/timecapsule-video-test.html` joins a real video room with camera and
microphone. It is a separate test page; the Live Table prototype is unchanged.

Roles: **Host** (camera, microphone, reads listeners' written questions and can
ask one to the table), **Take a chair** (camera and microphone, up to 8 at the
table including the host), **Listen in** (hears and sees, no camera or
microphone, can write a question that only the host sees).

Link to a named table: `video-test/timecapsule-video-test.html?table=free-will`

## Switching it on (one time, about 10 minutes)

1. Sign up at https://cloud.livekit.io (free "Build" plan, no card).
   Create a project.
2. In the project, open **Settings > API keys** and create a key. Copy three
   values: the **WebSocket URL** (starts with `wss://`), the **API key** and the
   **API secret**.
3. In Cloudflare: **Workers & Pages > timecapsule > Settings > Variables and
   Secrets**, for **Production** (and Preview if you test on a branch link),
   add as **Secret**:
   - `LIVEKIT_URL` = the WebSocket URL
   - `LIVEKIT_API_KEY` = the API key
   - `LIVEKIT_API_SECRET` = the API secret
   - optional `LIVEKIT_MAX_CHAIRS` = 8
4. Redeploy (Deployments > latest > Retry deployment), then open the page.

Never paste the secret into the repository: it is public.

## How it works

- `functions/api/video-token.js` (Cloudflare Pages Function) gives each person
  a short pass (6 hours) for one room, with what their role may do. It refuses a
  chair when the table is full and a second host. It sits behind the site
  password like every page.
- The page uses the open-source LiveKit browser library (`livekit-client`
  2.18.6, Apache 2.0) from jsDelivr.
- Nothing is recorded yet.

## Next steps

1. Bring the same connection into the Live Table page (its tiles, side panel
   and listener questions already exist as design).
2. Recording for Conversations: one track per person (LiveKit track egress)
   into Cloudflare R2, so a person who chooses Anonymous can be left out of
   the video and someone can withdraw later.
3. Transcripts: speech-to-text per person's audio track, EN/IT/ES/EL.
4. Accounts: the token service checks who the person is and their invite
   instead of a typed name.
