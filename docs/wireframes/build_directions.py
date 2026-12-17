#!/usr/bin/env python3
"""Builds docs/wireframes/directions.html: five UI directions x five screens, as HTML and CSS (no SVG).
Run: python3 docs/wireframes/build_directions.py"""
import html, pathlib

OUT = pathlib.Path(__file__).with_name("directions.html")
e = html.escape

# ---------- shared content (Session 1, topic "How text is produced") ----------
H = "A model picks a likely next piece of text, adds it, and repeats."
P1 = "A token is a small chunk of text, often a word or part of a word."
P2 = "The model does not look the answer up. It continues the text."
TOKENS = ["The", " under", "writer", " reviewed", " the", " sub", "rog", "ation", " claim", " and", " the", " policy", "holder", "'s", " deductible", "."]
TOPICS = [("Starting point", "done"), ("First moment", "done"), ("How text is produced", "now"), ("What it sees", "next"), ("The second moment", "next"), ("Handoff", "next")]
PAGES = [("Suggestion bar", "done", ""), ("Token view", "now", ""), ("Predict poll", "next", "poll"), ("Next-text bars", "next", ""), ("Variation", "next", ""), ("Deep dive: rare facts", "next", "dive")]
CUES = [("0:00", "Say", "A token is a small chunk of text, often a word or part of a word."),
        ("0:40", "Ask", "How many tokens does this sentence have?"),
        ("1:30", "Do", "Edit the sentence in the token view and read the new count aloud."),
        ("2:30", "Avoid", "Do not give a rule such as three quarters of a word.")]
VOTES = [("booked", 9), ("too small", 4), ("not sure", 3), ("cold", 1), ("painted", 0)]
PARTS = [("0", "Starting point", "6:00", "6:10", "done", "+0:10"), ("1", "First moment", "6:00", "5:20", "done", "-0:40"),
         ("2", "Place it", "18:00", "19:30", "done", "+1:30"), ("3", "How text is produced", "16:00", "11:40", "now", "on plan"),
         ("4", "What it sees", "18:00", "", "next", ""), ("5", "The second moment", "18:00", "", "next", ""), ("6", "Handoff", "8:00", "", "next", "")]

def tokview(cls=""):
    chips = "".join(f'<span class="chunk c{i%3}">{e(t).replace(" ", "&nbsp;")}</span>' for i, t in enumerate(TOKENS))
    return f'<div class="tokview {cls}"><div class="tv-h">OpenAI o200k_base tokenizer</div><div class="tv-in">The underwriter reviewed the subrogation claim and the policyholder\'s deductible.</div><div class="chunks">{chips}</div><div class="tv-c"><b>16 tokens</b> for 81 characters</div><small>Each tool cuts text in its own way.</small></div>'

def bars(total=23, h=""):
    mx = max(v for _, v in VOTES)
    rows = "".join(f'<div class="bar"><span class="bl">{e(k)}</span><span class="bt"><i style="width:{int(v/mx*100)}%"></i></span><span class="bv">{v}</span></div>' for k, v in VOTES)
    return f'<div class="bars">{rows}</div>'

def frame(label, inner, theme, w="", url="bulb.app/learner/company-ai-upskilling"):
    return f'<section class="shot"><div class="cap">{e(label)}</div><div class="frame {w}"><div class="chrome"><i class="dot"></i><i class="dot"></i><i class="dot"></i><span class="url">{e(url)}</span></div><div class="screen {theme}">{inner}</div></div></section>'

# ---------- learner ----------
def learner(t):
    rail = "".join(f'<li class="{s}">{"✓ " if s=="done" else ("● " if s=="now" else "○ ")}{e(n)}</li>' for n, s in TOPICS)
    if t == "A":
        return f'''<header class="hd"><b>My AI journey</b><span>AI in context › How text is produced</span><span class="ok">● Connected</span></header>
<div class="grid3"><nav class="rail"><h6>Session 1</h6><ul>{rail}</ul></nav>
<main class="txt"><h1>{H}</h1><p>{P1}</p><p>{P2}</p></main><aside class="viz">{tokview()}</aside></div>
<footer class="ft"><span>Page 14 of 52 · Topic 3 of 6</span><span><u>Pages so far</u> &nbsp; <u>My notes</u></span></footer>'''
    if t == "B":
        return f'''<div class="status"><b>STATUS:</b> Connected. The trainer is on page 14.</div>
<main class="txt"><h1>{H}</h1><p>{P1}</p><p>{P2}</p>{tokview("big")}</main>
<footer class="ft"><span><b>Page 14 of 52</b></span><button>Pages so far</button><button>My notes</button></footer>'''
    if t == "C":
        return f'''<header class="hd"><b>How text is produced</b><span>Page 14 of 52</span></header>
<div class="paper"><main class="txt"><h1>{H}</h1><p>{P1} The view below cuts a sentence the way one public tokenizer does.</p>{tokview()}<p>{P2}</p></main>
<aside class="margin"><h6>In the margin</h6><p><b>Token</b><br>A small chunk of text, often a word or part of a word.</p><h6>Earlier</h6><p>Page 12: the suggestion bar.</p><button>My notes</button></aside></div>'''
    if t == "D":
        return f'''<header class="hd"><b>My AI journey</b><span class="ok">● Connected</span></header><div class="prog"><i style="width:50%"></i></div><div class="progt">Topic 3 of 6</div>
<div class="cards2"><main class="card txt"><h1>{H}</h1><p>{P1}</p><p>{P2}</p></main><aside class="card"><h6>Try it</h6>{tokview()}</aside></div>
<footer class="ft"><button class="pill">Pages so far</button><button class="pill">My notes</button></footer>'''
    return f'''<div class="bento"><main class="tile big txt"><h1>{H}</h1><p>{P1}</p><p>{P2}</p></main><aside class="tile viz">{tokview()}</aside>
<div class="tile sm"><b class="ok">● Online</b><span>Page 14 of 52</span></div><div class="tile sm"><span>Topic</span><b>3 of 6</b></div>
<div class="tile sm"><span>Earlier</span><b>Page 12</b><small>Suggestion bar</small></div><div class="tile sm"><b>My notes</b><small>Pages so far</small></div></div>'''

def phone(t):
    return f'''<div class="pscreen"><div class="ph-h"><b>How text is produced</b><span class="ok">● Connected</span></div>
<div class="ph-b"><h2>{H}</h2><p>{P1}</p>{tokview("sm")}</div><div class="ph-f"><span>Page 14 of 52</span><button>Pages</button><button>My notes</button></div></div>'''

# ---------- cockpit ----------
def stage():
    return f'<div class="stage"><div class="mini"><h3>{H}</h3><p>{P1}</p>{tokview("mini")}</div><div class="stage-c">What the room sees</div></div>'
def navlist():
    items = ""
    for n, s in TOPICS:
        items += f'<li class="{s}">{"✓ " if s=="done" else ("● " if s=="now" else "○ ")}{e(n)}</li>'
        if s == "now":
            items += "<ol class='sub'>" + "".join(f'<li class="{ps}">{"✓ " if ps=="done" else ("→ " if ps=="now" else "")}{e(pn)}{" ●" if k=="poll" else ""}{" ◆" if k=="dive" else ""}</li>' for pn, ps, k in PAGES) + "</ol>"
    return f'<ul class="nav">{items}</ul>'
def script():
    return "<ol class='cues'>" + "".join(f'<li><time>{a}</time><b>{b}</b> {e(c)}</li>' for a, b, c in CUES) + "</ol>"
def status(t):
    return {"B": '<div class="status"><b>STATUS:</b> Live. 23 people connected. This page: 3 min 10 s of 4 min. Session: 41 min of 90.</div>'}.get(t, f'<div class="strip"><b class="ok">● Live</b><span>23 connected</span><span>Page 3:10 / 4:00</span><span>Topic 11:40 / 18:00</span><span>Session 41:20 / 90:00</span></div>')
def cockpit(t):
    ctrl = '<div class="ctrl"><button>Previous</button><button class="primary">Next: Predict poll ▶</button><small>Up next: Predict poll, 2 min</small><button class="ghost">Session ▾</button></div>'
    tabs = '<div class="tabs"><b>Script</b><span>Engagement</span><span>Deep dive ◆1</span><span>Cue</span><span>Sources</span></div>'
    if t == "A":
        return f'''{status(t)}<div class="cols3"><nav class="rail"><h6>Session 1</h6>{navlist()}<button class="ghost">Open map</button></nav><main>{stage()}{ctrl}</main><aside class="notes">{tabs}{script()}<div class="callout">◆ Deep dive ready: why a model can be wrong on rare facts</div></aside></div>'''
    if t == "B":
        return f'''{status(t)}<div class="cols2"><main>{stage()}<div class="ctrl big"><button>Previous</button><button class="primary">NEXT PAGE: Predict poll</button><button>Session menu</button><button>Map</button></div></main><aside class="notes"><h5>SAY NEXT</h5>{script()}<div class="callout"><b>Deep dive ready: 1</b> <button>Open</button></div><div class="callout"><b>Answers: 17 of 23</b> <button>Open</button></div></aside></div>'''
    if t == "C":
        return f'''{status(t)}<div class="paper cols2c"><main class="txt"><h4>The script</h4>{script()}{ctrl}</main><aside class="margin">{stage()}<p>◆ <b>Deep dive</b> in the margin</p><p><b>Sources</b></p><p><b>Answers</b> 17 of 23</p></aside></div>'''
    if t == "D":
        return f'''{status(t)}<div class="cards3"><nav class="card">{navlist()}</nav><main class="card">{stage()}{ctrl}</main><aside class="card">{tabs}{script()}<div class="callout">◆ Deep dive ready</div></aside></div>'''
    return f'''<div class="bento ck"><div class="tile sm"><b class="ok">● Live</b><span>23 connected</span></div><div class="tile sm"><span>Page time</span><b>3:10 / 4:00</b></div><div class="tile sm"><span>Topic time</span><b>11:40 / 18:00</b></div><div class="tile sm"><span>Session time</span><b>41:20 / 90:00</b></div>
<div class="tile wide">{stage()}{ctrl}</div><div class="tile">{tabs}{script()}</div><div class="tile"><h6>Answers 17 of 23</h6>{bars()}</div><div class="tile"><h6>◆ Deep dive</h6><p>Why a model can be wrong on rare facts. Adds about 3 min.</p></div></div>'''

# ---------- map ----------
def maprows(sym=True):
    out = ""
    for n, nm, plan, used, st, d in PARTS:
        pct = 0
        if used:
            m, s = used.split(":"); p, q = plan.split(":"); pct = min(100, int((int(m)*60+int(s)) / (int(p)*60+int(q)) * 100))
        over = d.startswith("+")
        out += f'<tr class="{st}"><td>{n}</td><td>{e(nm)}</td><td>{plan}</td><td>{used or "–"}</td><td><span class="pace"><i class="{"over" if over else ""}" style="width:{pct}%"></i></span></td><td>{"▲ over by "+d[1:] if over else ("on plan" if d=="on plan" else (d.replace("-","under by ") if d else ""))}</td><td>{"✓ done" if st=="done" else ("● now" if st=="now" else "○ next")}</td></tr>'
    return out
def mapscreen(t):
    head = '<div class="strip"><b>Session map</b><span>Planned 90:00</span><span>Used 41:20</span><span>Left 48:40</span><span class="warn">At this pace the session ends 3 min late. Suggestion: hand out part 4.</span></div>'
    key = '<div class="key">● interaction page &nbsp; ◆ deep dive &nbsp; ✓ done &nbsp; ○ to come &nbsp; ▲ over plan. Click a page to jump. Jumping back asks first.</div>'
    table = f'<table class="map"><thead><tr><th></th><th>Part</th><th>Plan</th><th>Used</th><th>Pace</th><th></th><th>State</th></tr></thead><tbody>{maprows()}</tbody></table>'
    if t in "AB":
        return head + table + '<div class="subrow"><b>Part 3 pages:</b> ✓ Suggestion bar &nbsp; → Token view &nbsp; ○ Predict poll ● &nbsp; ○ Next-text bars &nbsp; ○ Variation &nbsp; ○ Deep dive ◆</div>' + key
    if t == "C":
        rows = "".join(f'<li><span>{n}</span> {e(nm)} <i></i> <em>{plan} plan · {used or "–"} used</em></li>' for n, nm, plan, used, st, d in PARTS)
        return f'<div class="paper"><main class="txt"><h4>Contents</h4><ol class="toc">{rows}</ol>{key}</main><aside class="margin"><p><b>Used</b> 41:20 of 90:00</p><p class="warn">The session ends about 3 minutes late at this pace.</p></aside></div>'
    if t == "D":
        cards = "".join(f'<div class="card pc {st}"><h6>{n}</h6><b>{e(nm)}</b><span>{used or plan+" planned"}</span><em>{"✓ done" if st=="done" else ("● now" if st=="now" else "next")}</em></div>' for n, nm, plan, used, st, d in PARTS)
        return head + f'<div class="cards4">{cards}</div>' + key
    tiles = "".join(f'<div class="tile pc {st}"><h6>{n} {e(nm)}</h6><b>{used or plan}</b><span class="pace"><i style="width:{min(100,int((int(used.split(":")[0])*60+int(used.split(":")[1]))/(int(plan.split(":")[0])*60+int(plan.split(":")[1]))*100)) if used else 0}%"></i></span><small>{"over by "+d[1:] if d.startswith("+") else d or "next"}</small></div>' for n, nm, plan, used, st, d in PARTS)
    return head + f'<div class="bento tilesrow">{tiles}</div>' + key

# ---------- KPI ----------
def kpi(t):
    cta = '<button class="primary">Reveal results to the room ▶</button>'
    read = '<p class="read"><b>Read this:</b> two answers are above 20%. The room is split, so ask one learner from each side before revealing.</p><p class="sense"><b>Senses:</b> whether several endings look plausible before the reveal.<br><b>Trainer use:</b> if one answer leads by far, say that a fluent answer is not the same as a supported one.</p>'
    if t == "B":
        rows = "".join(f'<tr><td>{k}</td><td><b>{v}</b> {"person" if v==1 else "people"}</td><td>{round(v/17*100)} percent</td></tr>' for k, v in VOTES)
        return f'<div class="status"><b>PREDICT POLL.</b> 17 of 23 people have answered. 6 are still answering.</div><table class="big">{rows}</table>{read}<button class="primary big">REVEAL RESULTS TO THE ROOM</button>'
    if t == "C":
        return f'<div class="paper"><main class="txt"><h4>Predict poll: summary</h4><p>Seventeen of 23 learners have answered. The most common answer is “booked” (9). Four chose “too small” and three were not sure. The room is split between two answers, so one learner from each side can explain the choice before the results are shown.</p>{bars()}{cta}</main><aside class="margin">{read}</aside></div>'
    head = '<div class="strip"><b>Predict poll</b><span>open 1:20</span><span>17 of 23 answered (74%)</span><span>median time 0:48</span><span>6 still answering</span></div>'
    if t == "D":
        return head + f'<div class="cards3"><div class="card kp"><h6>Answered</h6><b>17 / 23</b></div><div class="card kp"><h6>Median time</h6><b>0:48</b></div><div class="card kp"><h6>Split</h6><b>2 answers</b></div></div><div class="card">{bars()}</div>{read}{cta}'
    if t == "E":
        return head + f'<div class="bento kp3"><div class="tile"><h6>Answered</h6><b class="n">17 / 23</b><small>74%</small></div><div class="tile"><h6>Median time</h6><b class="n">0:48</b></div><div class="tile wide">{bars()}</div><div class="tile wide">{read}{cta}</div></div>'
    return head + f'<div class="two"><div>{bars()}</div><div>{read}{cta}</div></div>'

# ---------- deep dive ----------
def deep(t):
    title = "Why a model can be wrong on rare facts"
    body = '<p><b>Use when:</b> a learner asks why it makes up facts. <b>Adds:</b> about 3 minutes.</p><p><b>Say:</b> “A model trained on text learns patterns. A rare, arbitrary fact has no pattern to learn from, so the model produces a fluent guess.”</p><p><b>Show:</b> a policy excerpt with an invented time limit.</p><p class="src"><b>Source:</b> OpenAI, why language models hallucinate.</p>'
    btns = '<div class="ctrl"><button class="primary">Show on the room display</button><button>Mark as used</button><button class="ghost">Skip</button></div>'
    if t == "B":
        return f'<div class="status"><b>DEEP DIVE</b> (optional, about 3 minutes)</div><h2>{title}</h2><p><b>Step 1</b> Say: “Rare facts cannot be predicted from patterns.”</p><p><b>Step 2</b> Show the policy excerpt.</p><p><b>Use it when</b> a learner asks why it makes up facts.</p><div class="ctrl big"><button class="primary">SHOW ON THE ROOM DISPLAY</button><button>MARK AS USED</button><button>SKIP</button></div>'
    if t == "C":
        return f'<div class="paper"><main class="txt"><h4>◆ {title}</h4><p>A model trained on text learns patterns. A rare fact has no pattern to learn from, so the model produces a fluent guess.</p><p class="src">Adds about 3 minutes. Use when a learner asks why it makes up facts.</p>{btns}</main><aside class="margin"><h6>Source</h6><p>OpenAI, why language models hallucinate.</p><h6>Other deep dives (8)</h6><p>Used 1 · unused 7</p></aside></div>'
    if t == "D":
        return f'<div class="card"><h5>◆ Optional: {title}</h5><details open><summary>When to use it</summary><p>A learner asks why it makes up facts. Adds about 3 minutes.</p></details><details open><summary>What to say</summary><p>“A rare, arbitrary fact has no pattern to learn from, so the model produces a fluent guess.”</p></details><details><summary>Source</summary></details>{btns}</div>'
    if t == "E":
        return f'<div class="bento dd"><div class="tile"><h6>◆ Rare facts</h6><b>{title}</b><small>Adds about 3 min</small></div><div class="tile"><h6>Use when</h6><p>A learner asks why it makes up facts.</p></div><div class="tile wide"><h6>Say</h6><p>“Rare facts cannot be predicted from patterns alone.”</p></div><div class="tile wide">{btns}<small>Source: OpenAI</small></div></div>'
    return f'<div class="dive"><h5>◆ {title}</h5>{body}{btns}</div>'

DIRS = [("A", "Swiss clear", "Minimalism and Swiss style. Grid, white space, hairline rules, one accent, no shadows. Closest to plain slides."),
        ("B", "Inclusive room", "Inclusive and accessible design. Contrast 7:1, 20 px body, words plus symbols for every status, 48 px targets."),
        ("C", "Reading page", "Editorial and paper style. Serif body, about 65 characters a line, margin column. Best for full sentences."),
        ("D", "Soft and friendly", "Soft UI. Rounded cards, gentle shadow, calm teal. Welcoming for people new to AI."),
        ("E", "Bento tiles", "Bento grid with data-dense tiles. Strongest for the trainer's numbers.")]

CSS = open(pathlib.Path(__file__).with_name("directions.css")).read()

def build():
    tabs = "".join(f'<input type="radio" name="d" id="t{k}" {"checked" if k=="A" else ""}><label for="t{k}">{k}. {n}</label>' for k, n, _ in DIRS)
    panels = ""
    for k, n, desc in DIRS:
        cockpit_w = "wide"
        panels += f'''<div class="panel" id="p{k}"><h2>{k}. {n}</h2><p class="desc">{e(desc)} Palette and type here are placeholders: the real values come from each journey's theme file.</p>
{frame("1 · Learner, laptop", learner(k), k)}
{frame("1b · Learner, phone", phone(k), k, w="phoneframe", url="bulb.app/learner")}
{frame("2 · Trainer cockpit", cockpit(k), k, url="bulb.app/trainer/company-ai-upskilling")}
{frame("3 · Trainer, session map", mapscreen(k), k, url="bulb.app/trainer/company-ai-upskilling#map")}
{frame("4 · Trainer, KPI view during an interaction", kpi(k), k, url="bulb.app/trainer/company-ai-upskilling#engagement")}
{frame("5 · Trainer, deep dive", deep(k), k, url="bulb.app/trainer/company-ai-upskilling#deep-dive")}</div>'''
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Five UI directions</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style></head><body><header class="top"><h1>Five UI directions, five screens each</h1><p>Session 1, topic “How text is produced”. Wireframe fidelity: real copy, real layout, placeholder palette. No animation.</p></header><div class="tabs-wrap">{tabs}{panels}</div></body></html>'

OUT.write_text(build(), encoding="utf-8")
print("wrote", OUT, OUT.stat().st_size)
