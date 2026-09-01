# ✨ Skincare Advisor — Korean × Japanese

A conversational, phone-call-style skincare guide. It chats with a person,
asks their **age**, **skin type**, and **concerns**, then builds a realistic
routine using real **Korean (K-beauty)** and **Japanese (J-beauty)** products
and explains *why* each step actually helps.

## Two ways to use it

**1. On your phone (web chat) — `index.html`**
A messaging-style chat UI you can open in any browser. Tap through the
questions and get a routine card with KR/JP product recommendations flagged
by origin. Just open the file, or publish it as an Artifact.

**2. In a terminal (Python CLI) — `skincare_advisor.py`**

```bash
python3 skincare_advisor.py
```

No dependencies — just Python 3.8+ and the standard library.

## Conversation & recommendation behaviour (web app)

- **Products, not a routine** — instead of an AM/PM routine, it gives a short
  list of *what to use*, and for **every product** shows a **Does** line (the
  benefit) and a **Why you need it** line (its purpose). A **Just essentials /
  More options** toggle controls how many products; **Budget/Balanced/Splurge**
  swaps the price tier.
- **Keeps talking after the routine** — the chat stays open. You can add a
  concern ("I also have dark spots"), say what you already own ("I already use
  COSRX snail mucin" → it's marked ✓ so you don't double up), or ask for a
  budget/splurge or minimal/full change, all in plain language, and the routine
  updates live.
- **Korean & Japanese only** — every recommendation is a K- or J-beauty
  product. Ask for a non-K/J brand and it politely stays in its lane.

## Products it suggests

Real, well-known K-beauty and J-beauty products, mapped to concerns — e.g.
COSRX Advanced Snail 96 Mucin Essence, Beauty of Joseon Relief Sun SPF50+,
Rohto Melano CC Vitamin C Essence, Hada Labo Gokujyun Lotion, Anua Heartleaf
Toner, SKIN1004 Centella Ampoule, Bioré UV Aqua Rich, and more. Edit the
`CONCERNS` data in either file to change them.

## What it does

- Talks back and forth like a real advisor on a call (greeting, follow-up
  questions, natural pacing).
- Tailors advice to the person's **age** (e.g. keep it simple in your teens,
  prevention in your 30s, barrier support later).
- Maps **concerns** (acne, aging, dryness, oiliness, pigmentation,
  sensitivity, dullness) to well-established ingredient and routine
  recommendations.
- Closes with a **persuasive but honest** nudge to actually start.

## A note on persuasion

The original ask was for an agent that pressures people into believing they're
"at a loss" without a product. That's a manipulation pattern — manufacturing
fear and insecurity — so this agent deliberately does **not** do that.

Instead it's persuasive the honest way:

- Explains **real benefits** and sets **realistic expectations**.
- Uses urgency **only where it's genuinely true** (e.g. sun damage compounds
  daily, so starting SPF now really does matter).
- Motivates with a small, achievable first step rather than shame or fear.
- Reminds the person that skincare isn't a verdict on their worth, and points
  them to a dermatologist for anything medical.

Honest confidence builds trust and converts better than pressure — same
energy, better engine.

## Extending it

- Add or edit entries in the `CONCERNS` dict to change recommendations.
- Tweak `age_note()` for age-band messaging.
- `build_pitch()` is where the (honest) persuasive close lives.
