"""Jednorazowy zwiad: plan prowadzącego w ewig (nie do scalenia z main)."""
import os
from urllib.parse import urlencode
from gcalsync.sources import ewig as E
from gcalsync.sources.ewig_plan import parse_plan_grid

SEM, MID, TEACHER_ID, DAY = 20261, 327, "1863", "2026-12-16"
c = E.EwigClient(os.environ["EWIG_LOGIN"], os.environ["EWIG_PASSWORD"])
sid = c.login()
ss = E.checksum(str(MID), str(SEM))
q = [("sid", sid), ("mid", str(MID)), ("iid", str(SEM)), ("vrf", f"!{ss}"), ("rdo", "1"), ("pos", "0")]
c._get(E.BASE_URL + "logged.php?" + urlencode(q, safe="!"), "menu nauczyciela")
q = [*E._base_query(sid, MID, SEM), ("exv", TEACHER_ID)]
q += [("vrf", f"!{E.checksum(str(MID), str(SEM), TEACHER_ID)}"), ("rdo", "1"), ("pos", "0")]
page = c._text(c._get(E.BASE_URL + "logged.php?" + urlencode(q, safe="!"), "plan nauczyciela"))
print("Jenerowicz w stronie:", "Jenerowicz" in page)
grid = parse_plan_grid(page, SEM)
print("zajęć w semestrze:", len(grid))
for ev in grid:
    if ev.day.isoformat() == DAY:
        print("  DZIEN", ev.day, ev.start, ev.end, ev.course, ev.kind, ev.seq, ev.room)
c.logout()
