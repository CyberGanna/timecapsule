"""Live Table, People tab, guest view: one chat icon on each other person's row opens Chat addressed to
that person only (Gabriele 2026-12-20: "maybe just add a chat icon to directly message a user").
Same icon and same action as the host's row; guests still see no mic, camera or Remove.
Idempotent, marker "tc-ppchat". Run after people-mic-cam/patch.py, before lang-dormant/ and fouc/.
  python3 people-chat/patch.py
"""
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'live-table')
OLD = '''</span></span>`}
      ${me||S.role==="guest"?"":`
'''
NEW = '''</span></span>`}
      ${/*tc-ppchat*/!me&&S.role==="guest"?`<button class="act" data-a="msg" data-n="${p.n}" aria-label="Chat with ${p.n}">${I.msg}</button>`:""}
      ${me||S.role==="guest"?"":`
'''
for name in ('timecapsule-live-table.html', 'timecapsule-live-table-real.html'):
    P = os.path.join(R, name); t = open(P, encoding='utf-8').read()
    if 'tc-ppchat' in t: print(name, 'already patched'); continue
    assert t.count(OLD) == 1, name + ': run people-mic-cam/patch.py first'
    open(P, 'w', encoding='utf-8').write(t.replace(OLD, NEW)); print(name, 'patched')
