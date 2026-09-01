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

- **Ingredients, not brands** — it tells you *what to use, when, and why*:
  each recommendation is a generic step/active (face wash, hydrating toner,
  niacinamide, vitamin C serum, salicylic acid, retinol, SPF…) with a **when**
  pill (e.g. "At night", "Every morning"), a **Does** line (benefit) and a
  **Why you need it** line (purpose). No specific products or price tiers, so
  you can buy any brand.
- **Keep it simple / Show everything** toggle controls how many actives.
- **Keeps talking after** — the chat stays open. Add a concern ("I also have
  dark spots"), say what you already use ("I already use niacinamide" → it's
  marked ✓ so you don't double up), or ask to simplify, all in plain language,
  and the list updates live.

## What it suggests

Well-established ingredients/steps mapped to concerns — e.g. salicylic acid
(BHA) for acne, retinol for fine lines, vitamin C serum for dark spots and
dullness, niacinamide for oil, hyaluronic acid for dryness, centella for
sensitivity, plus the everyday essentials (face wash, toner, moisturiser,
SPF). Edit the `ESSENTIALS` and `ACTIVES` data in `index.html` to change them.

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
