# -*- coding: utf-8 -*-
"""English edition of the Week 6 notebooks: hafta-06/lab.en.ipynb (student) and hafta-06/demo.en.ipynb (instructor).

Same experiments as h06_nb_uret.py, rewritten for an English-speaking class (English haystack, names and prompts).
Both run on the student's own machine against a local Ollama, not on Colab.

Usage (from the repo root):  python3 sunumlar/_uretici/h06_nb_uret_en.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MODEL = "qwen3.5:2b"


class Notebook:
    def __init__(self):
        self.cells = []

    def md(self, t):
        self.cells.append({"cell_type": "markdown", "metadata": {}, "source": t.strip("\n").splitlines(keepends=True)})

    def code(self, t):
        self.cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                           "source": t.strip("\n").splitlines(keepends=True)})

    def write(self, path):
        nb = {"cells": self.cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                                                 "language_info": {"name": "python", "version": "3.11"}},
              "nbformat": 4, "nbformat_minor": 5}
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"✔ {path} ({len(self.cells)} cells)")


WARNING = """
> ⚠️ **This notebook does not run on Colab.** It runs on your own computer against a local **Ollama**
> that is installed and running. No extra packages are needed.
"""

SETUP = f'''
import json, os, random, re, subprocess, time, urllib.request
from datetime import date

MODEL = os.environ.get("COURSE_MODEL", "{MODEL}")   # on a weak machine try "qwen3.5:0.8b"
URL = "http://localhost:11434/api/chat"
THINKING_OFF = True


def ask(messages, num_ctx=None, model=None, temperature=0):
    """One request to Ollama's own endpoint. Without num_ctx, Ollama's default window is used.
    Returns a dict: answer, read (input tokens the model actually read), generated, seconds."""
    global THINKING_OFF
    options = {{"temperature": temperature, "num_predict": 400}}     # answers are capped at 400 tokens
    if num_ctx:
        options["num_ctx"] = num_ctx
    t0 = time.perf_counter()
    while True:
        body = {{"model": model or MODEL, "messages": messages, "stream": False, "options": options}}
        if THINKING_OFF:
            body["think"] = False      # skips the long reasoning pass of thinking models, so measurements are fast
        req = urllib.request.Request(URL, data=json.dumps(body).encode("utf-8"),
                                     headers={{"Content-Type": "application/json"}})
        try:
            with urllib.request.urlopen(req, timeout=900) as r:
                d = json.loads(r.read().decode("utf-8"))
            break
        except urllib.error.HTTPError as h:
            if h.code == 400 and THINKING_OFF:
                THINKING_OFF = False           # this model does not know the "think" setting: retry without it
                continue
            raise RuntimeError(f"Ollama returned an error ({{h.code}}): {{h.read().decode('utf-8', 'ignore')[:200]}}") from None
        except urllib.error.URLError:
            raise RuntimeError("Could not reach Ollama. Is it running? (try `ollama list`)") from None
    return {{"answer": d["message"]["content"], "read": d.get("prompt_eval_count", 0),
            "generated": d.get("eval_count", 0), "seconds": time.perf_counter() - t0}}
'''

HAYSTACK = '''
# The haystack: unrelated, ordinary sentences (none of them contains an order number or an extension)
_SUBJECT = ["The shipping desk", "The warehouse lead", "The store manager", "The call center", "The accounting team",
            "The repair shop", "The new intern", "The regional rep", "The night shift", "The quality team"]
_VERB = ["turned in the weekly report on Tuesday", "rearranged the shelf layout", "sent the old printer out for repair",
         "moved the meeting to the afternoon", "printed the new labels", "updated the inventory list",
         "set aside the broken pallets", "replaced the window lights", "carried the return boxes upstairs",
         "closed the customer survey"]
_TAIL = ["and nobody objected.", "but the system ran slowly for a while.", "because the season was coming up.",
         "and it was noted in the log.", "but the spare part was late.", "and it was checked the next morning."]


def haystack(n_sentences, seed=0):
    r = random.Random(seed)
    return [f"{r.choice(_SUBJECT)} {r.choice(_VERB)} {r.choice(_TAIL)}" for _ in range(n_sentences)]


# Needles: made-up facts. Every trial uses a different person and number.
NEEDLES = [("Sally Akins", "48213"), ("Owen Teller", "90476"), ("Nora Kessler", "31859"),
           ("Blake Sharp", "62740"), ("Helen Dunn", "15398")]


def needle_sentence(name, number):
    return f"The order number for the customer named {name} was recorded as {number}."


def ask_easy(target_tokens, position, i):
    """Easy needle: a single sentence that shares its wording with the question."""
    name, number = NEEDLES[i]
    sentences = haystack(max(4, int(target_tokens * CHARS_PER_TOKEN / 82)), i)
    sentences.insert(int(len(sentences) * position), needle_sentence(name, number))
    r = ask([{"role": "user", "content": "<records>\\n" + " ".join(sentences) + "\\n</records>\\n\\n"
                                         f"What is the order number for the customer named {name}? Reply with the number only."}],
            num_ctx=window_for(target_tokens))
    return (number in r["answer"]), r


def build_needle(target_tokens, position, i):
    """Two-hop needle: the answer needs two separate sentences to be combined.
    'Who prepared the order?' and 'that person's extension' go around position (0–1);
    the extensions of two other employees are scattered through the haystack."""
    r = random.Random(300 + i)
    customer, employee = NEEDLES[i][0], NEEDLES[(i + 1) % 5][0]
    number = str(r.randrange(1000, 9999))
    sentences = haystack(max(4, int(target_tokens * CHARS_PER_TOKEN / 82)), i)
    for k in (2, 3):
        sentences.insert(r.randrange(len(sentences)),
                         f"The phone extension of the employee named {NEEDLES[(i + k) % 5][0]} is {r.randrange(1000, 9999)}.")
    at = int(len(sentences) * position)
    sentences.insert(at, f"The order for the customer named {customer} was prepared by {employee}.")
    sentences.insert(min(len(sentences), at + 6), f"The phone extension of the employee named {employee} is {number}.")
    question = f"What is the phone extension of the person who prepared the order for the customer named {customer}? Reply with the number only."
    return " ".join(sentences), question, number


def ask_needle(target_tokens, position, i):
    text, question, number = build_needle(target_tokens, position, i)
    r = ask([{"role": "user", "content": f"<records>\\n{text}\\n</records>\\n\\n{question}"}],
            num_ctx=window_for(target_tokens))
    return (number in r["answer"]), r
'''

CALIBRATE = '''
# Calibration: how many characters is one token for this model?
sample = " ".join(haystack(60))
r = ask([{"role": "user", "content": sample + "\\n\\nReply with just 'ok'."}], num_ctx=4096)
CHARS_PER_TOKEN = len(sample) / max(1, r["read"])
print(f"{len(sample)} characters → {r['read']} tokens  ·  1 token ≈ {CHARS_PER_TOKEN:.2f} characters")


def window_for(target_tokens):
    """A window with headroom so the text, the question and the answer all fit."""
    return int(target_tokens * 1.15) + 512
'''

WINDOW = '''
# Window experiment: one code at the START of the text, another at the END, and we ask for both.
body = " ".join(haystack(1200, seed=7))                     # roughly 15–20 thousand tokens
question = [{"role": "user", "content": f"<text>\\nSTART CODE: HERON-31. {body} END CODE: DAISY-84.\\n</text>\\n\\n"
                                        "What are the START CODE and the END CODE in the text? Do not repeat the text; reply with the two codes only."}]
FALLBACK_MODEL = "qwen3.5:2b-q8_0"     # a build that honors the window setting (the MLX build on Apple Silicon does not)


def window_experiment(model):
    reads = []
    for label, ctx in [("default window", None), ("num_ctx = 4096", 4096), ("num_ctx = 32768", 32768)]:
        r = ask(question, num_ctx=ctx, model=model)
        start, end = "HERON-31" in r["answer"], "DAISY-84" in r["answer"]
        print(f"{label:16} read {r['read']:6} tokens · start code {'✓' if start else '✕'} · end code {'✓' if end else '✕'} · {r['seconds']:.1f} s")
        print("   answer:", r["answer"].strip().replace("\\n", " ")[:110])
        reads.append(r["read"])
    return reads


print("Model:", MODEL)
reads = window_experiment(MODEL)
if reads[1] > 4096:
    print(f"\\n⚠ We pinned the window to 4,096 but the model read {reads[1]} tokens: this build ignores the window setting")
    print(f"  (builds that run on MLX on Apple Silicon do). The same experiment with {FALLBACK_MODEL}:\\n")
    try:
        window_experiment(FALLBACK_MODEL)
    except RuntimeError as err:
        print("  That build is not on your machine. In a terminal:  ollama pull", FALLBACK_MODEL, " — then rerun this cell.")
        print("  (", str(err)[:120], ")")
'''

CHAT = '''
# A 15-turn chat: the customer ID is given in the first turn, followed by 13 turns of long, unrelated tool output.
def build_chat(number, seed=0):
    m = [{"role": "system", "content": "You are a support assistant for a store. Keep answers short and clear."},
         {"role": "user", "content": f"Hi. By the way, my customer ID is {number}, in case you need it."},
         {"role": "assistant", "content": "Noted. How can I help?"}]
    for i in range(13):
        m.append({"role": "user", "content": f"Can you pull the weekly records for branch {i + 1}?"})
        m.append({"role": "assistant", "content": "Records: " + " ".join(haystack(22, seed * 100 + i))})
    m.append({"role": "user", "content": "Thanks. One last thing: what was my customer ID? Reply with the number only."})
    return m


def full_history(m):
    return m


def last_six(m):
    """Window trimming: the system message plus only the last 6 messages."""
    return [m[0]] + m[-6:]


def clip_outputs(m, limit=160):
    """Fixed-size clipping: every message stays, long assistant outputs are cut to their first 160 characters."""
    return [dict(x, content=x["content"][:limit] + " […clipped]") if x["role"] == "assistant" and len(x["content"]) > limit else x
            for x in m]


def summarize(m):
    """Summarization: the last 4 messages stay as they are, everything before is summarized by the model (one extra request)."""
    old = "\\n".join(f"{x['role']}: {x['content']}" for x in m[1:-4])
    s = ask([{"role": "user", "content": "Summarize the conversation below in at most 4 sentences:\\n\\n" + old}], num_ctx=WINDOW_3)
    return [m[0], {"role": "user", "content": "Summary of the earlier conversation: " + s["answer"].strip()}] + m[-4:]


ARMS = [("full history", full_history), ("last 6 messages", last_six), ("clip outputs", clip_outputs), ("summarize", summarize)]
STRATEGY = {}      # arm -> (recalled, trials, average tokens read, average seconds)


def measure_strategies(numbers):
    for label, arm in ARMS:
        correct, read, secs = 0, 0, 0.0
        for i, number in enumerate(numbers):
            t0 = time.perf_counter()
            r = ask(arm(build_chat(number, seed=i)), num_ctx=WINDOW_3)
            secs += time.perf_counter() - t0
            read += r["read"]
            correct += number in r["answer"]
        n = len(numbers)
        STRATEGY[label] = (correct, n, read // n, secs / n)
        print(f"{label:16} recall {correct}/{n} · read ≈ {read // n:6} tokens · {secs / n:5.1f} s/turn")
'''


# ═══════════════════════════ DEMO ═══════════════════════════
def demo():
    d = Notebook()
    d.md(f"""
# Week 6 · Lecture demos

{WARNING}

**Before class:** have `ollama pull {MODEL}` done and run the notebook top to bottom once.
On Apple Silicon also pull `qwen3.5:2b-q8_0`: the default build ignores the window setting, and H6·1 needs a build that honors it.

| Section | Slide | What it shows |
|---|---|---|
| H6·1 | What the model card says, what Ollama uses | The same long text: default window, pinned window, opened window |
| H6·2 | Does position matter? | The same two-hop fact at the start, middle and end |
| H6·3 | The compaction debate | The same chat, four history strategies: recall, tokens, time |
""")
    d.code(SETUP)
    d.code(HAYSTACK)
    d.md("""
## H6·1 · What the model card says, what Ollama uses

First the model card. Look at the `context length` line.
""")
    d.code("print(subprocess.run(['ollama', 'show', MODEL], capture_output=True, text=True).stdout)")
    d.md("""
Now the experiment: one code at the **start** of the text and another at the **end**. The `read` column is the number
of tokens the model actually read. If the text is longer than that, the rest was **silently dropped** — no error, no warning.

Three rows: Ollama's **default** window on this machine, a window **pinned** to 4,096 and a window opened to 32,768.
The default row is a measurement and varies by machine. If the model ignores the window setting (the MLX build on
Apple Silicon does), the cell says so and repeats the experiment with `qwen3.5:2b-q8_0`, where the cut is visible.
""")
    d.code(WINDOW)
    d.md("""
**Ask the class:** which code went missing in the 4,096 row? Did the model say it was missing, or did it make one up?
Write the default row's `read` value on the board. If the whole text was read (compare with the third row), the default
window on this machine is larger than this text; if it is smaller, that number is Ollama's real default window here.
""")
    d.md("## H6·2 · Does position matter?\n\nA two-hop question: “who prepared the order” and “that person's extension” are in separate sentences. The same two sentences at the start, middle and end; same haystack, 24 thousand tokens. (One trial proves nothing; the lab runs five per cell.)")
    d.code(CALIBRATE)
    d.code('''
LENGTH = 24000
for label, position in [("start", 0.05), ("middle", 0.50), ("end", 0.95)]:
    ok, r = ask_needle(LENGTH, position, 0)
    print(f"{label:7} read {r['read']:6} · {'✓' if ok else '✕'} · answer: {r['answer'].strip()[:60]}")
''')
    d.md("## H6·3 · Four history strategies\n\nThe customer ID is given in the first turn and asked for 13 turns later. Which strategy remembers, and which is cheap?")
    d.code("WINDOW_3 = 16384")
    d.code(CHAT)
    d.code('measure_strategies(["77302", "40915"])')
    d.md("""
**For the board:** “last 6 messages” is cheap but deletes the ID. “Clip outputs” is about as cheap and keeps it, because
what gets clipped is unrelated tool output. “Summarize” costs an extra request, and whether the ID makes it into the
summary is left to chance. Which one is right depends on **where the critical fact lives**.
""")
    d.write(ROOT / "hafta-06/demo.en.ipynb")


# ═══════════════════════════ LAB ═══════════════════════════
def lab():
    d = Notebook()
    d.md(f"""
# Week 6 · Lab: Measuring context

{WARNING}

Today you measure three things: the window Ollama **actually** uses, the effect of **where** a fact sits, and the
**recall-versus-cost** trade-off of four history strategies.

| Step | Time | What you do |
|---|---|---|
| 1 · The window trap | 10 min | What does the model card say, what does Ollama use, and where does the rest go? |
| 2 · Position experiment | 20 min | A two-hop question, 3 positions × 4 lengths × 5 trials |
| 3 · History strategies | 20 min | Full history, last 6 messages, clipped outputs, summarization |
| 4 · Decide and submit | 10 min | Name the constraint first; `results.md` |

About 90 requests in total. Long-context requests are slow: **while a cell runs, read the next step.**
On a slow machine or with 8 GB of memory, use the `FAST = True` line at the top of step 2.
""")
    d.md("## Step 1 · The window trap (10 min)\n\nSetup first, then the model card. Note the `context length` value.")
    d.code(SETUP)
    d.code("print(subprocess.run(['ollama', 'show', MODEL], capture_output=True, text=True).stdout)")
    d.code(HAYSTACK)
    d.md("""
Ollama's documentation gives three different answers for the default window (4,096 · 2,048 · “depends on GPU memory”).
When the documentation disagrees with itself, there is one thing to do: **measure.**

The experiment below puts one code at the start of the text and another at the end, and asks for both.
`read` is the number of input tokens the model actually read. Three rows: the **default** window on this machine,
a window **pinned** to 4,096 and a window opened to 32,768.

If your model ignores the window setting (the MLX build on Apple Silicon does), the cell says so and repeats the
experiment with `qwen3.5:2b-q8_0`. If you do not have that build, run `ollama pull qwen3.5:2b-q8_0` (2.7 GB); if you
cannot download it, look at your neighbor's output. The rest of the lab is not affected.
""")
    d.code(WINDOW)
    d.md("""
**Write down (it goes into results.md):**

1. What was `read` with the default window? Is it the same as `context length` on the model card? Was the whole text
   read (compare with the third row)?
2. In the 4,096 row, what was `read` (it can be even less than 4,096)? Which code went missing: start or end?
   Did the model say so, or did it make something up? Copy the answer exactly.
3. Look at `ollama ps` (the cell below): recent versions have a **CONTEXT** column showing the window currently
   loaded. What happened to `SIZE` when the window changed? That is the “context” part of last week's ×1.2 margin.
4. Is your neighbor's default window the same as yours? If not, how do your machines differ?
""")
    d.code("print(subprocess.run(['ollama', 'ps'], capture_output=True, text=True).stdout)")
    d.md("""
## Step 2 · Position experiment (20 min)

Two sentences are buried in a haystack of unrelated sentences: *“The order for the customer named X was prepared by Y.”*
and *“The phone extension of the employee named Y is 1234.”* The question needs both: *“What is the phone extension of
the person who prepared the order for X?”* The haystack also contains other employees' extensions.

Only two things change: the **position** of those two sentences and the **length** of the haystack.

Calibration first: how many characters is one token for this model?
""")
    d.code(CALIBRATE)
    d.md("**Predict, then run:** which position will be worst? What happens as the text gets longer?")
    d.code('''
FAST = False           # slow machine or 8 GB of memory: set to True (2 lengths × 3 trials)
LENGTHS = [2000, 8000] if FAST else [2000, 8000, 16000, 32000]
TRIALS = 3 if FAST else 5
POSITIONS = [("start", 0.05), ("middle", 0.50), ("end", 0.95)]
CURVE = {}             # (length, position) -> number correct

for length in LENGTHS:
    for label, position in POSITIONS:
        correct, t0 = 0, time.perf_counter()
        for i in range(TRIALS):
            ok, r = ask_needle(length, position, i)
            correct += ok
        CURVE[(length, label)] = correct
        print(f"{length:6} tokens · {label:7} → {correct}/{TRIALS}   ({time.perf_counter() - t0:.0f} s, read ≈ {r['read']})")
''')
    d.code('''
print(f"{'length':>8} | {'start':>6} {'middle':>6} {'end':>6}")
for n in LENGTHS:
    print(f"{n:8} | " + " ".join(f"{CURVE[(n, k)]}/{TRIALS}".rjust(6) for k, _ in POSITIONS))
print("\\nConvert to percentages and enter them at: istem-muhendisligi-dersi.vercel.app/h06/ortada?lang=en")
''')
    d.md("""
**Look at:**

- Which position is best and which is worst? In the 2023 paper the start and end were strong and the middle was weak
  (a U). Is only the end strong for your model? Does length change the table, or is the gap there in short texts too?
- When the model was wrong, what did it write: “I don't know”, or another employee's extension?
- Is `read` close to the target length? If not, the window is silently cutting again.
- A difference of 1 in 5 trials can be noise (remember your noise floor from last week).
""")
    d.md("""
## Step 3 · History strategies (20 min)

A 15-turn support chat: the customer gives their ID **in the first turn**, 13 turns of long, unrelated tool output
follow, and the ID is asked for **in the last turn**. Four arms:

| Arm | What it does |
|---|---|
| full history | Touches nothing |
| last 6 messages | Drops the older messages |
| clip outputs | Keeps every message; long tool outputs are cut to their first 160 characters |
| summarize | Has the model summarize the older part (one extra request); the last 4 messages stay as they are |

**Predict:** which one remembers? Which is cheapest? Are they the same arm?
""")
    d.code("WINDOW_3 = 16384      # all four arms are measured with the same window")
    d.code(CHAT)
    d.code('measure_strategies(["77302", "40915", "58163", "29470", "63058"] if not FAST else ["77302", "40915", "58163"])')
    d.md("""
**Discuss:**

- “Last 6 messages” and “clip outputs” both cut text; why does one forget and the other remember?
- In how many trials did summarization keep the ID? When it did not, what did the answer look like: “I don't know”,
  or an invented number? (In lecture we called this **silent memory loss**.)
- The real cost of the summarize arm is higher than the table shows: writing the summary took a separate request.
""")
    d.md("""
## Step 4 · Decide and submit (10 min)

**Name the constraint first.** Three constraints can justify compaction: not fitting in the window, cost or latency,
and a *measured* drop in quality. Which of them did you actually observe?
""")
    d.code('''
lines = ["# Week 6 · Lab results", "", f"Date: {date.today().isoformat()} · Model: {MODEL}", "",
         "## 1 · Window", "",
         "- context length on the model card: (fill in)",
         "- tokens read with the default window: (fill in)",
         "- which code went missing at 4,096, and did the model say so or make something up? (fill in)", "",
         "## 2 · Position experiment", "", "| Length | start | middle | end |", "|---|---|---|---|"]
for n in LENGTHS:
    lines.append(f"| {n} | " + " | ".join(f"{CURVE[(n, k)]}/{TRIALS}" for k, _ in POSITIONS) + " |")
lines += ["", "## 3 · History strategies", "", "| Arm | Recall | Tokens read | Time |", "|---|---|---|---|"]
for label, (ok, n, tok, sec) in STRATEGY.items():
    lines.append(f"| {label} | {ok}/{n} | {tok} | {sec:.1f} s |")
lines += ["", "## 4 · My decision", "",
          "(Which constraint was really there: not fitting, cost/latency, a quality drop, or none? "
          "Which arm would you choose for this chat, and why? 3–4 sentences, with your numbers.)", ""]
open("results.md", "w", encoding="utf-8").write("\\n".join(lines))
print("\\n".join(lines))
''')
    d.md("**Submit:** `lab.en.ipynb` (with outputs) and `results.md`, in the `week-06/` folder of your course repository.")
    d.md("""
## Optional · What happens when the question gets easier?

Same haystack, same length; this time the answer is in a single sentence and the question shares its wording:
*“The order number for the customer named X was recorded as 48213.”* → *“What is the order number for the customer named X?”*

Predict: will the position gap still show?
""")
    d.code('''
for label, position in POSITIONS:
    correct = sum(ask_easy(16000, position, i)[0] for i in range(TRIALS))
    print(f"16000 tokens · easy question · {label:7} → {correct}/{TRIALS}   (two-hop question: {CURVE.get((16000, label), '-')}/{TRIALS})")
''')
    d.md("""
The price of a long context depends on the question: finding a fact that matches word for word is easy; combining
two facts, or picking the right one among look-alikes, is hard. Which kind do the questions in your own project resemble?
""")
    d.write(ROOT / "hafta-06/lab.en.ipynb")


demo()
lab()
