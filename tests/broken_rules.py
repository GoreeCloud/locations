#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Takes one safety rule at a time out of a copy of the engine and expects its tests to notice.

Usage: broken_rules.py CODI

A rule that can be removed while every test still passes is not protected by a test. That is a failure here.
"""
import pathlib
import shutil
import subprocess
import sys
import tempfile

ENGINE = pathlib.Path(__file__).resolve().parent.parent / "engine"
RULES = [
    # file, what it says, what it would say without the rule
    ("sharing", "if by != s.owner { fail", "if by == \"\" { fail"),
    ("sharing", "g.viewer == viewer and not g.ended", "not g.ended"),
    ("sharing", "and not g.ended.is_some() and", "and"),
    ("sharing", "and now < g.until.otherwise(now + 1)", ""),
    ("sharing", "if t >= g.from and ready", "if ready"),
    ("sharing", "{ now - t <= g.back }", "{ true }"),
    ("sharing", "if level == 3 { true } else { settled }", "true"),
    ("sharing", "and (newest or sorted[i + 1].time() / QUARTER > slot)", ""),
    ("sharing", "if best > 0 and (try s.may_show(o))", "if best > 0"),
    ("sharing", "+ geo.reach(STEP) + o.radius()", "+ geo.reach(STEP)"),
    ("sharing", "h.radius + geo.reach(STEP) + o.radius()", "h.radius + o.radius()"),
    ("sharing", "geo.middle(o.at(), STEP)", "geo.middle(o.at(), 1000)"),
    ("sharing", "p.from <= t and t <= p.until.otherwise(t)", "false"),
    ("sharing", "    if s.paused() { return seen }\n", ""),
    ("sharing", "if o.owned_by() != s.owner { fail \"these are points of somebody else\" }", ""),
    ("sharing", "all.filter(fn(o) = s.device == Option.Some(o.source()))", "all"),
    ("sharing", "(by != s.owner and by != s.grants[number].viewer)", "false"),
    ("sharing", "time: (o.time() / QUARTER + 1) * QUARTER", "time: o.time()"),
    ("sharing", "place: try geo.middle(o.at(), size)", "place: o.at()"),
    ("sharing", "* vague(o.radius() / geo.reach(size))", ""),
    ("sharing", "if who == s.owner { fail", "if false { fail"),
    ("sharing", "if end <= now { fail", "if false { fail"),
    ("sharing", "if by != keeper { fail", "if false { fail"),
    ("sharing", "if by == owner { fail", "if false { fail"),
    ("sharing", "if not s.is_child(now) { fail", "if false { fail"),
    ("sharing", "if s.keeper != Option.Some(by) { fail", "if false { fail"),
    ("sharing", "w.guardian == viewer and not w.ended", "not w.ended"),
    ("sharing", "w.guardian == viewer and not w.ended", "w.guardian == viewer"),
    ("sharing", "o.time() >= first and o.time() >= w.from", "o.time() >= first"),
    ("sharing", "o.time() >= first and o.time() >= w.from", "o.time() >= w.from"),
    ("sharing", "all.filter(fn(o) = o.source() == w.device)", "all"),
    ("sharing", "    for w in s.guards { if s.is_child(now) and not w.ended { all.push(", "    for w in s.guards { if false { all.push("),
    ("sharing", "    s.keeper = Option.None\n", ""),
    ("sharing", "s.keeper.is_some() and now < s.grown", "s.keeper.is_some()"),
    ("sharing", "s.keeper.is_some() and now < s.grown", "s.keeper.is_some() and now <= s.grown"),
    ("sharing", "if s.is_child(now) and w.guardian == viewer", "if w.guardian == viewer"),
    ("sharing", "if s.is_child(now) and not w.ended { all", "if not w.ended { all"),
    ("sharing", "if s.grown <= now { fail", "if false { fail"),
    ("sharing", ".ns / 1000000 > now { fail", ".ns / 1000000 > now + now { fail"),
    ("sharing", "parse_int() + 18}", "parse_int() + 19}"),
    ("observation", "if r.device != d.id { fail", "if false { fail"),
    ("observation", "if d.removed.is_some() { fail", "if false { fail"),
    ("observation", "if by != d.owner { fail", "if false { fail"),
    ("observation", "if r.recorded < d.enrolled { fail", "if false { fail"),
    ("observation", "if r.recorded > received + AHEAD { fail", "if false { fail"),
    ("observation", "if r.recorded < received - WAITING { fail", "if false { fail"),
    ("observation", "if place.latitude() == 0 and place.longitude() == 0 { fail", "if false { fail"),
    ("observation", "if not (r.accuracy > 0.0 and r.accuracy <= 100000.0)", "if r.accuracy <= 0.0 or r.accuracy > 100000.0"),
    ("observation", "k.place == o.place and ", ""),
    ("observation", "if not letter and b != 45", "if false and b != 45"),
    ("geo", "if far < 60 * DEGREE { return 1 }", "if far < 90 * DEGREE { return 1 }"),
    ("geo", "radians(around(a.lon - b.lon))", "radians(a.lon - b.lon + 1)"),
    ("geo", "* 0.76", "* 0.70"),
]


def tests(codi, folder, name):
    try:
        return subprocess.run([codi, "test", f"{folder}/{name}.codi"], capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return None


def main():
    codi = sys.argv[1]
    unnoticed = []
    with tempfile.TemporaryDirectory() as top:
        for number, (name, rule, without) in enumerate(RULES):
            folder = pathlib.Path(top) / str(number)
            shutil.copytree(ENGINE, folder)
            path = folder / f"{name}.codi"
            text = path.read_text(encoding="utf-8")
            assert text.count(rule) == 1, f"{name}: {text.count(rule)} places for {rule!r}"
            path.write_text(text.replace(rule, without), encoding="utf-8")
            done = tests(codi, folder, name)
            # Only a test that failed counts. Code that does not compile proves nothing.
            if done is None or "FAIL " not in done.stdout + done.stderr:
                unnoticed.append(f"{name}: {rule}\n{'' if done is None else (done.stdout + done.stderr)[-400:]}")
    print(f"{len(RULES) - len(unnoticed)} of {len(RULES)} broken rules were noticed")
    if unnoticed:
        sys.exit("not noticed:\n" + "\n".join(unnoticed))


main()
