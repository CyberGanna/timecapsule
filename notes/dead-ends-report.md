# Dead ends and missing connections: site check, 29 November 2026

I went through all 32 pages listed on the prototype index, on desktop and phone widths, and in English, Italian, Spanish and Greek. A script clicked every button and checked every link, then I walked the main journeys by hand: find and join a table, create a table, after the table (rate, tip, how you appear, save), sign in, sign up, notifications, chats, People, Search, TimeCoins and Settings.

**The short version:** no link on the site is broken, and none points to claude.ai. I found 7 real problems and fixed them, and they are now on the main site. The worst was that the Profile page froze completely in Italian, Spanish and Greek. Below that are 10 questions where the fix is a design choice, each with my recommendation.

## Fixed (live on the main site)

| # | Where | What was wrong | Now |
|---|---|---|---|
| 1 | [Profile](../profile/timecapsule-profile-v2.html#lang=it) in IT, ES, EL | The page froze and never finished loading. Two bits of code kept forcing the English words "Feedbacks" and "What is in the universe?" back in, and the translator kept changing them back, forever. Every "My profile" link and every person's name leads here, so this blocked a large part of the site in three languages. | Loads straight away in all four languages, and switching language works. |
| 2 | Profile, the line under the name, in IT, ES, EL | Showed "Anfitrión · Thessaloniki …" (Host). The "Host ·" was removed only in English. | Shows "Thessaloniki · Member since March 2026" in every language. |
| 3 | [Tables I hosted](../help/live-pages/hosttables.html) (Profile, "See all tables") | **Join**, **Save a chair** and the live and upcoming rows opened an **old copy of the Table page**. | They open the real Table page. |
| 4 | [People](../help/live-pages/people.html) | **Join** on someone who is live right now went to the Tables page instead of their table. | It opens their table, ready to join. |
| 5 | [Search](../search/timecapsule-search.html#q=free) | **Join** on a live table went straight into the live table, so you skipped the "Ready to join?" step (name or alias, mic, camera). | It goes through the Table page, the same way as on the Tables page. |
| 6 | [Sign up](../onboarding/timecapsule-onboarding.html) | "Already have an account? **Sign in**" did nothing. | It opens Sign in. |
| 7 | World globe and landing globe | A small script error came up in the first moments of the globe animation. You couldn't see it, but it was a real error. | Gone. |

All 7 fixes are in `dead-ends/patch.py`, which can be run again safely. Re-run it after rebuilding Profile v2, Tables I hosted, People, Search, Sign up, World or the landing page.

## Questions for you (design choices, nothing changed)

1. **A table you create disappears.** After "Your table is open!", the new table doesn't show on the Tables page, in My tables, on your Profile or in Search. Only "Show table" finds it. *My recommendation:* show it under My tables (Hosting) and on the Tables page with the "My tables" chip. The Table page already reads the saved table, so this is a small step.
2. **World globe: "In the real app this opens the table".** On World and on the landing page globe, **Join table** on a dot's card, and **Pull up a chair** while listening, only change their text to that sentence. The only exception is Pull up a chair on the first sample table, which works. *My recommendation:* open the Table page for that table, showing that dot's question and topic.
3. **Who is "you"?** Sign in says "Welcome back, Gregory" and My profile is Gregory's. But the Table page, sign-up, the after-the-table steps and Conversations call you Gabriele. *My recommendation:* make Gabriele the signed-in person everywhere and keep Gregory as the host you visit. That needs an owner version of the Profile for Gabriele, so it's a bigger change.
4. **Every person opens the same profile.** On People, Search and Chats, Lena, Omar, Priya and everyone else open Gregory's profile. *My recommendation:* fine for a prototype, but tell testers. Or make the Profile show the name and photo of the person you clicked.
5. **The topic lists don't match.** Tables use the 15 topics. Sign-up interests offer Climate, Design, Memoir and Repair, and leave out Society, Wellbeing, Books & Films, Work & Tech and Languages. The globes show Climate, Food, Psychology and Design. *My recommendation:* use the same 15 topics everywhere.
6. **Sign out does nothing.** In the avatar menu on every page it is a dead link. In Settings it shows the message "Signed out (prototype)". *My recommendation:* go to the landing page in its signed-out view.
7. **My conversations: "Joined" is empty.** The sample person sat at Gregory's free will table (the conversation page says "was at the table"), but the Joined tab says "Nothing here yet". *My recommendation:* list the conversations they joined there.
8. **TimeCoins page: "Use" offers tables in the past.** The extra chair and extra time picker lists tables on 10, 12 and 15 November. *My recommendation:* use upcoming dates, worked out from today like the Table page does.
9. **Search: table titles can't be clicked.** Only the Join button (live tables) and Transcript (past tables) do anything. *My recommendation:* make the title open the Table page.
10. **Old copies of pages are still online.** Old copies of the Table, World, Profile, Search, Notifications, Invite and TimeCoins pages sit in `help/live-pages/`, and old edge-state copies sit in `edge-states/pages/`. After fix 3 nothing links to them, but they can still be opened by address, and some build scripts read from that folder. *My recommendation:* remove the ones no build script uses, at the next rebuild.

## What I checked and found fine

- **Links:** every link on every page goes to a page that exists. No links point to claude.ai, every page has the phone viewport setting, and the chosen language follows you on every click.
- **Wording:** in all four languages there is no "Discussions", "Agenda", "Moderator" or "My library" in what a visitor sees, and TimeCapsule and TimeCoins are spelled right.
- **Table page:** Save a chair, Add to calendar, Give up my chair, the waitlist on a full table, Invite and Join all work. Join goes to "Ready to join?" and then into the live table. The cancelled and removed states have a way out.
- **Live table:** Leave, Go back in and Done (back to the Tables page) work, and the end of the table leads to rating.
- **After the table:** rating, then tips (or "Skip anyway"), then "How do you appear", then the closing screens with their links all work.
- **Create a table:** you can't open the table before picking a topic and writing a question. After that, the success screen's Show table, Invite people and Back to tables all work.
- **Sign in, sign up and the rest:** sign in goes to the Tables page, and the four sign-up steps end on "Join the conversation". The Notifications actions, Chats (reply, invite to a table), the Settings dialogs and the Invite page share options all work.

Not covered: the Admin page and the emails preview were only link-checked, not walked step by step.
