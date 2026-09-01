#!/usr/bin/env python3
"""
Skincare Advisor - a conversational, phone-call-style skincare guide.

It talks with a person, asks about their age, skin type, and concerns,
then builds a realistic routine and explains *why* each step helps.

Design note on persuasion
--------------------------
This agent is meant to be warm and genuinely persuasive - but honestly so.
It motivates people by explaining real benefits and setting realistic
expectations. It deliberately does NOT manufacture fear, shame people about
their appearance, invent scarcity, or claim someone is "doomed" without a
product. Honest confidence builds trust and actually works better than
pressure. See build_pitch() for how urgency is framed only where it is true.

No third-party dependencies - runs anywhere with Python 3.8+:
    python3 skincare_advisor.py
"""

from __future__ import annotations

import sys
import textwrap
import time
from dataclasses import dataclass, field


# --------------------------------------------------------------------------
# Knowledge base
# --------------------------------------------------------------------------

@dataclass
class Concern:
    key: str
    label: str
    # Real, well-established ingredient/step recommendations.
    steps: list[str]
    # An honest reason this matters - the persuasive "why".
    why: str


# Concern -> recommended steps + honest motivation.
CONCERNS: dict[str, Concern] = {
    "acne": Concern(
        key="acne",
        label="Acne / breakouts",
        steps=[
            "Gentle non-stripping gel cleanser, morning and night",
            "Salicylic acid (BHA) 2% a few nights a week to keep pores clear",
            "Lightweight oil-free moisturizer (skipping it makes oil worse, not better)",
            "Consider adapalene/benzoyl peroxide if things stay stubborn - "
            "worth a quick chat with a pharmacist or derm",
        ],
        why="Consistency is the whole game with acne - the actives need a few "
            "weeks to work, so starting a simple routine you'll actually stick "
            "to beats a complicated one you'll abandon.",
    ),
    "aging": Concern(
        key="aging",
        label="Fine lines / early aging",
        steps=[
            "Broad-spectrum SPF 30+ every single morning (the #1 anti-aging step, full stop)",
            "A retinoid at night, started slow (2x/week, build up)",
            "Vitamin C serum in the morning for brightness and extra sun protection",
            "A richer moisturizer to support the skin barrier",
        ],
        why="Sun exposure drives the large majority of visible skin aging, and "
            "it genuinely compounds day by day - so daily SPF is the one habit "
            "that pays off the most, and the sooner it's routine the better.",
    ),
    "dryness": Concern(
        key="dryness",
        label="Dryness / flaking",
        steps=[
            "Creamy, non-foaming cleanser (foaming ones can strip you further)",
            "A humectant serum with hyaluronic acid or glycerin on damp skin",
            "A moisturizer with ceramides to rebuild the barrier",
            "SPF in the morning - sun damage worsens dryness",
        ],
        why="Dry skin is usually a barrier problem, and barriers repair steadily "
            "with the right moisture - most people feel a real difference within "
            "a week or two of consistent use.",
    ),
    "oily": Concern(
        key="oily",
        label="Oiliness / large pores",
        steps=[
            "Gentle gel or foaming cleanser twice daily",
            "Niacinamide serum to help regulate oil and refine the look of pores",
            "A light gel moisturizer - yes, oily skin still needs moisture",
            "Oil-free SPF in the morning",
        ],
        why="Over-washing backfires by triggering more oil, so the win here is a "
            "balanced routine rather than aggressive scrubbing - niacinamide is a "
            "gentle, well-tolerated way to keep things in check.",
    ),
    "pigmentation": Concern(
        key="pigmentation",
        label="Dark spots / uneven tone",
        steps=[
            "Vitamin C serum in the morning",
            "Daily broad-spectrum SPF 30+ (spots darken with sun, guaranteed)",
            "A gentle exfoliating acid (AHA) 1-2x/week",
            "Niacinamide or azelaic acid to even tone over time",
        ],
        why="Pigmentation fades slowly and only if you protect from the sun while "
            "you treat it - SPF isn't optional here, it's what makes everything "
            "else actually work.",
    ),
    "sensitivity": Concern(
        key="sensitivity",
        label="Redness / sensitivity",
        steps=[
            "Fragrance-free gentle cleanser",
            "A simple ceramide moisturizer - keep the routine short",
            "Mineral (zinc/titanium) SPF, which tends to be calmer on reactive skin",
            "Patch-test any new active before using it on the whole face",
        ],
        why="With sensitive skin, less is genuinely more - a short, boring routine "
            "gives your barrier the calm it needs, and you can add actives one at a "
            "time later once things settle.",
    ),
    "dullness": Concern(
        key="dullness",
        label="Dullness / lack of glow",
        steps=[
            "Vitamin C serum in the morning for radiance",
            "A gentle AHA exfoliant 1-2x/week to clear dead-skin buildup",
            "Good hydration - a hyaluronic acid serum under moisturizer",
            "Daily SPF to keep the results you build",
        ],
        why="Dullness is usually buildup plus dehydration, both very fixable - "
            "most people see brighter skin within a couple of weeks, which is a "
            "nice early payoff that keeps the routine easy to stick to.",
    ),
}


def age_note(age: int) -> str:
    """An honest, age-appropriate framing - encouragement, not fear."""
    if age < 18:
        return ("At your age the best move is genuinely simple: gentle cleanser, "
                "light moisturizer, and daily sunscreen. Skip the harsh actives - "
                "your skin doesn't need them yet, and gentle wins.")
    if age < 25:
        return ("Your 20s are a great time to lock in easy habits - especially "
                "daily SPF. It's the highest-payoff thing you can do, and it's "
                "far easier to start now than to undo damage later.")
    if age < 40:
        return ("This is a smart age to add a little prevention - a retinoid and "
                "vitamin C alongside your SPF - while keeping things realistic and "
                "sustainable.")
    if age < 55:
        return ("Supporting your skin barrier and staying consistent with SPF and "
                "a retinoid pays real, visible dividends now - steady beats "
                "aggressive every time.")
    return ("Hydration, barrier support, and gentle consistent care are the "
            "priorities - your skin responds well to kindness and routine, so "
            "we'll keep it comfortable and effective.")


# --------------------------------------------------------------------------
# Conversation helpers (the "phone call" feel)
# --------------------------------------------------------------------------

WRAP = textwrap.TextWrapper(width=76, subsequent_indent="   ")


def say(text: str, pause: float = 0.35) -> None:
    """Print like the advisor is speaking, with a small natural pause."""
    for para in text.split("\n"):
        print(WRAP.fill(para) if para.strip() else "")
    # A short beat makes the exchange feel conversational rather than a dump.
    try:
        time.sleep(pause)
    except KeyboardInterrupt:
        raise


def ask(prompt: str) -> str:
    try:
        return input(f"{prompt}\n> ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        say("No worries at all - take care of yourself, and come back anytime. Bye! 👋", 0)
        sys.exit(0)


# --------------------------------------------------------------------------
# Intake
# --------------------------------------------------------------------------

@dataclass
class Profile:
    name: str = ""
    age: int = 0
    skin_type: str = ""
    concerns: list[str] = field(default_factory=list)


def get_name() -> str:
    say("Hi there! 👋 Thanks for hopping on - I'm your skincare guide.")
    say("I'll ask a few quick questions, then build you a routine that actually "
        "fits your skin. Nothing salesy, I promise - just what works.")
    name = ask("First up - what should I call you?")
    return name.split()[0].title() if name else "there"


def get_age(name: str) -> int:
    while True:
        raw = ask(f"Lovely to meet you, {name}. How old are you? (helps me tailor things)")
        digits = "".join(c for c in raw if c.isdigit())
        if digits and 5 <= int(digits) <= 120:
            return int(digits)
        say("Hmm, I didn't quite catch a valid age there - mind giving me a number?")


def get_skin_type() -> str:
    say("Got it. Now, how would you describe your skin most days?")
    options = {
        "1": "oily",
        "2": "dry",
        "3": "combination",
        "4": "normal",
        "5": "sensitive",
        "6": "not sure",
    }
    say("  1) Oily   2) Dry   3) Combination   4) Normal   5) Sensitive   6) Not sure", 0)
    while True:
        raw = ask("Pick a number (or just tell me):").lower()
        if raw in options:
            return options[raw]
        for v in options.values():
            if v.split()[0] in raw:
                return v
        say("No problem - just pick 1 through 6, or describe it in your own words.")


def get_concerns() -> list[str]:
    say("Last thing - what's actually bugging you about your skin right now? "
        "You can pick as many as you like.")
    listing = "  " + "   ".join(
        f"{i}) {c.label}" for i, c in enumerate(CONCERNS.values(), start=1)
    )
    keys = list(CONCERNS.keys())
    say(listing, 0)
    raw = ask("Give me the numbers or keywords (e.g. '1, 3' or 'acne, dark spots'):").lower()

    chosen: list[str] = []
    # Match by number.
    for token in raw.replace(",", " ").split():
        if token.isdigit() and 1 <= int(token) <= len(keys):
            k = keys[int(token) - 1]
            if k not in chosen:
                chosen.append(k)
    # Match by keyword.
    for k, c in CONCERNS.items():
        hay = f"{k} {c.label}".lower()
        if k not in chosen and any(w in hay for w in raw.split() if len(w) > 2):
            chosen.append(k)

    if not chosen:
        say("All good - I'll set you up with a solid, gentle everyday routine that "
            "keeps skin healthy across the board.")
        chosen = ["dryness"]  # a safe, universally-kind default
    return chosen


# --------------------------------------------------------------------------
# Recommendation + honest pitch
# --------------------------------------------------------------------------

def build_routine(profile: Profile) -> list[str]:
    """Merge steps from all concerns, de-duplicated, order-preserving."""
    steps: list[str] = []
    for key in profile.concerns:
        for step in CONCERNS[key].steps:
            if step not in steps:
                steps.append(step)
    return steps


def build_pitch(profile: Profile) -> str:
    """
    The persuasive close - honest version.

    Urgency is only invoked where it is factually true (e.g. sun damage
    genuinely compounds daily). We never tell someone they're "at a loss"
    or worthless without a product. We motivate with real benefit and a
    small, achievable first step.
    """
    first_concern = CONCERNS[profile.concerns[0]]
    return (
        f"Here's my honest take, {profile.name}: you don't need a bathroom full "
        f"of products - you need a few right ones, used consistently. "
        f"{first_concern.why} "
        f"The hardest part is just starting, so pick even one step from the list "
        f"and do it tonight. That single habit is what actually moves the needle - "
        f"and future-you will genuinely thank you for it. 💪"
    )


def deliver(profile: Profile) -> None:
    say(f"\nOkay {profile.name}, here's what I'd genuinely recommend. 👇")
    say(age_note(profile.age))

    print()
    say("Your concerns, and why each one's worth caring about:", 0)
    for key in profile.concerns:
        c = CONCERNS[key]
        say(f"\n• {c.label}", 0)
        say(f"    {c.why}", 0)

    print()
    say("Your routine (keep it this simple):", 0)
    for i, step in enumerate(build_routine(profile), start=1):
        say(f"  {i}. {step}", 0)

    print()
    say(build_pitch(profile))

    print()
    say("One more honest note: skincare helps, but it's not magic and it's not a "
        "verdict on your worth. If anything's painful, spreading, or worrying you, "
        "please see a dermatologist - that's the real pro move. 🩺")
    say(f"Thanks for chatting, {profile.name}. You've got this. 👋", 0)


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main() -> None:
    print("=" * 60)
    print("        ✨  SKINCARE ADVISOR  ✨   (type Ctrl+C to leave)")
    print("=" * 60)
    print()

    name = get_name()
    profile = Profile(name=name)
    profile.age = get_age(name)
    profile.skin_type = get_skin_type()
    profile.concerns = get_concerns()

    deliver(profile)


if __name__ == "__main__":
    main()
