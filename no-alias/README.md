# Alias is switched off (2026-12-09)

Gabriele: "Let's drop it. Keep it in case I want to bring it back."
People sit as themselves. After a table the only choice is **As myself** or **Anonymous**.

Nothing was deleted. `no-alias/patch.py` only takes Alias out of view:

- the "Show me at the table as" choice in the take-a-chair, join and host sheets (Tables page, Table page, Host a table, Live Table), and the "You're back as" line;
- Settings > Aliases, the FAQ entry "How do aliases work?" and the Guides line;
- the "As my alias" appear choice on the saved conversation (the prototype can no longer be put in the alias state);
- sentences that said "first name or an alias" (Table page, Settings, FAQ, Guides, Terms and Privacy, landing, onboarding, Invite) now speak of the name only.

Still in the repo, untouched: `alias-nudge/`, `alias-help/`, `alias-appear/`, `alias-sugmenu/`, `aliases-settings/`,
the mock-ups in `aliases/`, all alias code inside the pages and every dictionary string. Admin was not changed.

## After rebuilding a page

Run the alias patches as before, then `python3 no-alias/patch.py`, then `fouc/patch.py` last.
If no-alias is skipped after a rebuild, Alias shows again on that page.

## To bring Alias back

    python3 no-alias/patch.py --restore

This is the exact reverse (checked: the pages return to what they were, plus a few unused translation lines).
Then stop running `no-alias/patch.py` after rebuilds.
