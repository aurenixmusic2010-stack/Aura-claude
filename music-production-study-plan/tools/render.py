"""Write PLAN.md (the plan as one readable page) and plan.js (the data for index.html) from plan.json.

Usage, from the music-production-study-plan folder:
    python3 tools/render.py
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

with open(os.path.join(ROOT, "plan.json"), encoding="utf-8") as f:
    plan = json.load(f)

with open(os.path.join(ROOT, "plan.js"), "w", encoding="utf-8") as f:
    f.write("window.PLAN=" + json.dumps(plan, ensure_ascii=False, separators=(",", ":")) + ";\n")


def yt(vid):
    return "https://www.youtube.com/watch?v=" + vid


def md(text):
    return text.replace("|", "\\|")


phases, weeks = plan["phases"], plan["weeks"]
out = []
add = out.append

add("# Music production study plan\n")
add("From your first beat in FL Studio to your own song that fuses electronic pop, melodic EDM and synthwave. "
    f"**About an hour a day** for **{plan['stats']['weeks']} weeks** (about 2 years; about 1 year at 2 hours a day), "
    f"with **{plan['stats']['videos']} free YouTube lessons**. Every topic comes in order: theory, hooks, sound design, "
    "drums, arrangement, mixing, vocals, mastering, release, then the fusion.\n")
add("For the interactive version with checkboxes, a timeline and dates from your start date, open `index.html` in a browser.\n")

add("## How each week works\n")
add("- **Weekdays: learn, then make.** About 20 minutes of the week’s lessons, then 40 minutes in FL Studio trying what you just saw. Watch at 1.25× if you like.")
add("- **Weekend: do.** The “Do” task, about 2 hours. This is where the skill sticks.")
add("- **Every day: 10 minutes.** 5 minutes of ear training, a few chords on the keys, and one hummed hook into your phone’s voice memos.")
add("- **Falling behind is normal.** The weeks are a guide, not a deadline. Skip a week if you can already do its task in an hour.\n")

add("## Overview\n")
add("| Weeks | Phase | Deliverable |")
add("|---|---|---|")
for ph in phases:
    a = min(b["start"] for b in ph["blocks"])
    z = max(b["end"] for b in ph["blocks"])
    add(f"| {a}–{z} | [{md(ph['title'])}](#phase-{ph['key']}) | {md(ph['deliverable'])} |")
add("")

add("## Every topic has its own weeks\n")
add("| Topic | Covers | Weeks |")
add("|---|---|---|")
for c in plan["checklist"]:
    links = ", ".join(f"[{n}](#week-{n})" for n in c["w"])
    add(f"| {md(c['t'])} | {md(c['s'])} | {links} |")
add("")

add("## The banger blueprint: four lanes, one song\n")
add("*Used in weeks 88–104.* One hook, heard in the first 10 seconds, that comes back as a vocal, a lead and a chop, "
    "inside a song that loops back to its own start. Take one thing from each lane, then add what only you have.\n")
add("| Lane | What to take |")
add("|---|---|")
for lane, take in [
    ("Alan Walker", "Melody and emotion: a minor-key hook simple enough to sing, played by a layered, voice-like lead, with piano intros and cinematic size."),
    ("The Chainsmokers", "The song: personal, conversational lyrics, a vocal you believe, and a drop that turns the chorus into big chords and chops. Their heavy side brings hard drums."),
    ("VXLLAIN and Navjaxx", "The mood and the edit moment: dreamy-dark synthwave, a short looping lead drowned in reverb, punchy phonk-leaning drums, sped-up and slowed versions."),
    ("Classic synthwave", "The palette: Juno-style pads, arpeggiated bass, FM keys, gated snares and tape warmth. Nostalgia you can hear."),
    ("You", "What nobody else has: your story in the lyric, your own signature sounds, and one surprise in every song."),
]:
    add(f"| **{lane}** | {take} |")
add("")
add("A starting arrangement at about 105 BPM, 80 bars, ≈ 3:03. Follow it for fusion track 1, then break one rule on purpose.\n")
add("| Section | Bars | Starts | What happens |")
add("|---|---|---|---|")
for row in [
    ("Intro", 4, "0:00", "Hook tease. Filtered synthwave arp plus a chopped preview of the vocal hook."),
    ("Verse 1", 8, "0:09", "Intimate. Close vocal, Juno pad, 8th-note bass, soft gated snare."),
    ("Pre-chorus", 4, "0:27", "Lift. Rising chords and melody, riser, drums thin out."),
    ("Chorus", 8, "0:37", "The title line. Full chords and the vocal hook, sung."),
    ("Drop 1", 8, "0:55", "Same hook, instrumental. Walker-style lead plus vocal chops over sidechained supersaws and heavy drums, arp underneath."),
    ("Verse 2", 8, "1:13", "The switch. Half-time, phonk-leaning drums, distorted 808, cowbell counter-melody."),
    ("Pre-chorus 2", 4, "1:31", "Lift again, shorter, so the chorus comes sooner."),
    ("Chorus 2", 8, "1:41", "Bigger. Add harmonies and a counter-melody."),
    ("Drop 2", 8, "1:59", "Same hook, new twist: a new drum pattern or an FM bell doubling the lead."),
    ("Bridge", 8, "2:17", "The heart moment. Strip to piano or FM keys and voice. One beat of silence before the end."),
    ("Final drop", 8, "2:35", "Everything at once. Optional key lift. The vocal hook and lead together."),
    ("Outro", 4, "2:54", "Loop back. The intro arp again, so the end runs straight into the start on replay."),
]:
    add("| {} | {} | {} | {} |".format(*row))
add("")
add("**Rules**\n")
for rule, why in [
    ("Hook in the first 10 seconds.", "Even as a tease. Listeners decide fast."),
    ("One hook, three costumes.", "The same melody as the vocal, the lead and the chop. Hearing it three ways makes it stick."),
    ("Hummable after one play.", "About 4–8 notes, mostly steps, one leap, lots of repetition."),
    ("One surprise per song.", "A borrowed chord, a rhythm switch, a beat of silence or a genre turn. This is what stops it sounding generic."),
    ("A line only you could write.", "One real, specific image in the lyric. Specific feels personal; personal touches the heart."),
    ("No stock hooks.", "Never an unchanged preset or a sample-pack loop as the main hook."),
    ("Short and loopable.", "Under about 3:10, with an outro that flows back into the intro. That is how replays happen."),
    ("Test before you release.", "Play it once to 10 people. If most can’t hum it the next day, rewrite the hook, not the mix."),
]:
    add(f"1. **{rule}** {why}")
add("")
add("No plan can promise a billion views. This one makes you able to write songs that have a real shot, "
    "and to release enough of them that one can break.\n")

for pi, ph in enumerate(phases):
    a = min(b["start"] for b in ph["blocks"])
    z = max(b["end"] for b in ph["blocks"])
    add(f'<a id="phase-{ph["key"]}"></a>\n')
    add(f"## Weeks {a}–{z}: {ph['title']}\n")
    add(f"{ph['intro']}\n")
    add(f"- **Covers:** {ph['course']}")
    add(f"- **By the end:** {ph['deliverable']}\n")
    for w in (w for w in weeks if w["p"] == pi):
        add(f'<a id="week-{w["w"]}"></a>\n')
        add(f"### Week {w['w']}: {w['t']}\n")
        add(f"*{w['b']}, week {w['k']} of {w['n']}*\n")
        add("**Covers:** " + ", ".join(w["l"]) + "\n")
        add("**Watch**\n")
        for v in w["v"]:
            add(f"- [{v['t']}]({yt(v['id'])})")
        add("")
        if w["r"]:
            add("**Free resources:** " + ", ".join(f"[{r['t']}]({r['u']})" for r in w["r"]) + "\n")
        if w["s"]:
            add("**Listen:** " + ", ".join(f"[{s['t']}]({yt(s['id'])})" for s in w["s"]) + "\n")
        add("**Do**\n")
        for t in w["tasks"]:
            add(f"- [ ] {t}")
        add("")

add("## Your free toolkit and gear\n")
add("Everything below is free except FL Studio and the gear. Install the free tools in week 1.\n")
for grp in plan["resources"]:
    add(f"**{grp['t']}**\n")
    for r in grp["items"]:
        add(f"- [{r['t']}]({r['u']})")
    add("")
add("**Gear**\n")
for g in plan["gear"]:
    add(f"- {g}")
add("")

add("## Notes\n")
add("- The plan uses FL Studio, which Alan Walker and much of the phonk and edit-synthwave scene use; every concept also works in Ableton Live or Logic.")
add("- Every watch link opens one specific YouTube lesson picked for that topic, and every Listen link opens the song’s official upload. If a video has been taken down, look up its title on YouTube.")
add("- Remakes of other artists’ songs are for private study only. Never release one.")

with open(os.path.join(ROOT, "PLAN.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
print("PLAN.md and plan.js written:", len(weeks), "weeks")
