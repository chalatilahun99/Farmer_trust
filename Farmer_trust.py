"""Whom Should a Farmer Trust?

A philosophy project by Chala Tilahun Kebaba about phone-based coffee leaf
disease advice for farmers in Gindeberet, Oromia, Ethiopia.

Run:  python farmer_trust.py
Needs Python 3.8 or newer and no extra packages.
"""

import textwrap

WIDTH = 72

SECTIONS = {
    "1": ("Summary and research proposal", [
        "This project explores one central question and two related ones: when is a farmer justified in trusting advice from a machine? The case is phone-based advice on coffee leaf disease in Afaan Oromo, focused on smallholder farmers in Gindeberet, Oromia, Ethiopia.",
        "Agricultural software is often presented as an engineering challenge: capture a clear photograph, train a classifier, and translate the output into a local language. Philosophy reveals what engineering alone leaves unsettled. Naming a disease on a screen is a technical output; earning rational reliance when a household harvest is at stake is an epistemic and moral achievement.",
        "CORE THESIS: A farmer in Gindeberet is justified in relying on a machine only when three conditions hold together: there is local evidence that the system works on crops like theirs, the system communicates clearly when it is unsure, and an identifiable person or institution can be held responsible for its mistakes.",
    ]),
    "2": ("Why this question matters to me", [
        "I was born in Kiltu Senbeta, Oromia. Growing up close to farming life taught me that agricultural advice is never merely abstract information. A recommendation to prune, spray, wait or uproot affects real labor, scarce cash and food security for an entire season. A phone might one day identify a disease on a coffee leaf, but naming a disease is not the same as earning a farmer's trust.",
        "Gindeberet farmers weigh advice inside living social networks of neighbours, experienced growers, family members and community conversations, where speakers have histories and reputations. Asking what must be true before a farmer acts on a machine's answer connects classical epistemology to everyday decisions in Oromia.",
        "Choosing philosophy reflects how I think across disciplines. Coding and mathematics help me understand how automated tools produce outputs, while philosophy lets me ask the prior question that equations cannot answer by themselves: when ought a person treat an automated output as a good reason to act?",
    ]),
    "3": ("Research questions", [
        "Central question: When is trust in another person's word, or in a machine's output, justified?",
        "Language and trust: Does advice in a farmer's own language (Afaan Oromo) become more trustworthy, or only easier to believe?",
        "Moral responsibility: Who is responsible when a farmer follows wrong advice and loses part of a harvest?",
        "Separating these questions prevents a common mistake. Developers often treat comprehension, confidence and justification as the same property. A message can be fluent in Afaan Oromo and reassuring while still lacking local evidence, honest uncertainty signals and clear accountability.",
    ]),
    "4": ("Philosophical background: testimony", [
        "Philosophers disagree about testimony, which is how we gain justified belief by relying on what others tell us.",
        "REDUCTIONISM, HUME (1748): Trust in a report should rest on experience of how reliable such reports are. We weigh past accuracy, track records in comparable situations and possible sources of error. Strength: protects farmers from adopting untested tools before local performance is shown. Gap: individual farmers lack field-level error rates across local coffee varieties and lighting conditions.",
        "ANTI-REDUCTIONISM, REID (1764): We are naturally and reasonably disposed to trust what others tell us unless there is reason to doubt it. Inquiry would stall if every listener had to check every speaker's record first. Strength: explains how practical knowledge moves between trusted neighbours. Gap: default trust evolved around accountable speakers, not opaque systems whose mistakes look like confident answers.",
        "Neither philosopher faced advice from a machine that cannot easily explain itself. Applying both to phone-based diagnosis exposes a gap in each account when the source is software rather than a neighbour.",
        "MY STANDARD: Reliance requires local evidence, explicit uncertainty and human accountability. It matches safeguards farmers already look for in community advice, but needs institutional follow-through beyond building and translating an app.",
    ]),
    "5": ("Why a machine is not just a silent witness", [
        "With an experienced neighbour, testimony comes in shared context. The farmer can see whether the neighbour grows coffee under similar conditions, notice hesitation, ask follow-up questions and remember how last season's advice turned out.",
        "A phone strips away those cues unless designers replace them. A screen shows one label with the same visual polish whether the model draws on strong local examples or guesses from an unfamiliar photograph. Because these reasons for doubt are hidden, Reid's default trust becomes fragile, while Hume's demand for a track record is hard for a lone farmer to satisfy.",
    ]),
    "6": ("My position: three conditions", [
        "CONDITION 1, LOCAL EVIDENCE: A tool tested on photographs from elsewhere does not automatically earn trust in Gindeberet. Leaf appearance, shade, soil stress, moisture and overlapping symptoms can change how a disease looks on a camera. Evidence must come from crops grown in comparable conditions.",
        "This adapts Hume without placing an unfair burden on each household. Farmers should not gamble a harvest to learn whether a tool works locally; that evidence must exist before the tool is offered as guidance.",
        "CONDITION 2, COMMUNICATED UNCERTAINTY: If a leaf is blurred, shadowed or shows unfamiliar marks, a careful neighbour says, 'I am not sure. Let us look closer or ask someone else.' A machine deserves reliance only if it signals low confidence plainly instead of forcing one confident label.",
        "Without this, the farmer cannot detect reasons for doubt in the sense Reid's view requires. Signalling doubt turns a command into an honest prompt to verify.",
        "CONDITION 3, HUMAN ACCOUNTABILITY: Software cannot absorb the loss of a harvest, feel obligation to a household or answer questions in a community meeting. A developer, distributor or sponsoring program must stand behind the tool and answer for its errors.",
        "Accountability connects epistemology to ethics. Knowing who stands behind a claim gives a reason to expect care beforehand and a fair path to review what went wrong afterward.",
    ]),
    "7": ("Language and trust: Afaan Oromo", [
        "Delivering advice in Afaan Oromo is genuinely valuable. Clear local phrasing prevents translation errors, respects the listener's dignity and lets farmers inspect what is recommended.",
        "Yet fluency does not create evidence. A poorly tested claim translated smoothly is just as unreliable as before. Familiar wording can even lower a listener's guard, making an untested machine sound like a familiar neighbour.",
        "COMPREHENSION: Farmers understand symptoms, steps and warnings, but this does not guarantee that the diagnosis matches the leaf in front of them.",
        "PSYCHOLOGICAL EASE: Instructions feel natural and approachable, but smooth phrasing can create misplaced confidence by masking weak evidence.",
        "EPISTEMIC WARRANT: Farmers can question terms and spot contradictions with local experience, but local testing, honest doubt signals and accountable people are still required.",
        "So language access is necessary for respectful communication but is not a substitute for justification. Good design states plainly when an image is unclear and names who is responsible.",
    ]),
    "8": ("Moral responsibility for a lost harvest", [
        "In ordinary advice, responsibility follows agency, foreseeability and care. A neighbour who speaks carelessly or hides doubt carries more blame than one who warns honestly.",
        "With a phone, responsibility can fragment among the model's builders, the translators, the organization that introduced the tool and the farmer. If each points to another, the person with the least control over the software absorbs the whole loss.",
        "My framework blocks that evasion. Placing advice in a farmer's hands carries a duty to ensure local testing, clear warnings and a named point of responsibility first. A farmer who takes reasonable care should not be solely blamed for a hidden failure in the tool.",
    ]),
    "9": ("Objections and replies", [
        "OBJECTION 1: Farmers already act on advice they cannot check, so why hold a machine to a higher standard?",
        "REPLY: The standard need not be higher. A trusted neighbour has a known record and can be questioned and held to account. A machine should meet the same conditions. This is not anti-technology bias: it does not ask machines to be infallible. Human advisers err too. What makes relying on them reasonable is openness about limits and membership in a community where claims can be challenged.",
        "OBJECTION 2: During a disease outbreak, waiting for certainty can itself cost part of a harvest.",
        "REPLY: Honest uncertainty does not force paralysis; it tells the farmer how much weight an answer can bear. A tentative result can justify inspecting more leaves or consulting a grower, while costly or irreversible steps wait for advice that meets all three conditions.",
    ]),
    "10": ("Fieldwork protocol", [
        "This is the planned protocol. Every conversation explains the purpose first, asks permission, keeps names private and gives no farming advice.",
        "STAGE 1, READING: Study Hume and Reid on testimony with notes on automated advice, to clarify competing standards. Safeguard: cite only texts actually read and separate their claims from my argument.",
        "STAGE 2, LISTENING: Short conversations in Afaan Oromo with Gindeberet farmers about whose advice they trust, to see whether evidence, doubt and accountability appear in real reasoning.",
        "STAGE 3, SYNTHESIS: Compare the themes with reductionism, anti-reductionism and the three conditions, and refine objections and replies. Safeguard: do not generalize beyond the small group spoken with.",
    ]),
    "11": ("Limits, skills and references", [
        "LIMITS: A few conversations cannot speak for all farmers. They test the argument but do not prove it statistically. No advice app was built; the contribution is clarifying the standards a future tool should meet.",
        "LANGUAGES: Afaan Oromo, Amharic, English and Chinese.",
        "TECHNICAL SKILLS: Coding and mathematics, which ground my analysis of machine outputs, uncertainty and error.",
        "SCHOOL ACTIVITIES: Agricultural, Environmental Conservation, and Science and Technology clubs; English debate and panel discussions.",
        "Hume, D. (1748). An Enquiry Concerning Human Understanding.",
        "Reid, T. (1764). An Inquiry into the Human Mind, on the Principles of Common Sense.",
    ]),
}

CONDITIONS = [
    ("Is there local evidence that it works on crops like yours?",
     "Local evidence is missing."),
    ("Does it say clearly when it is unsure?",
     "It does not communicate uncertainty."),
    ("Is a person or institution responsible for its mistakes?",
     "Nobody is accountable for errors."),
]


def show(title, paragraphs):
    """Print one section with wrapped lines."""
    print("\n" + "=" * WIDTH)
    print(title.upper())
    print("=" * WIDTH)
    for paragraph in paragraphs:
        print(textwrap.fill(paragraph, WIDTH))
        print()


def judge(answers):
    """Apply the three conditions. All three must hold."""
    failures = [problem for (_, problem), ok in zip(CONDITIONS, answers) if not ok]
    return not failures, failures


def ask_yes_no(question):
    while True:
        reply = input(f"{question} (y/n): ").strip().lower()
        if reply in ("y", "yes"):
            return True
        if reply in ("n", "no"):
            return False
        print("Please type y or n.")


def run_test():
    show("Should the farmer rely on this advice?",
         ["Answer three questions about a phone advice tool."])
    justified, failures = judge([ask_yes_no(q) for q, _ in CONDITIONS])
    if justified:
        print("\nReliance is justified under my framework. This does not mean the advice cannot be wrong.")
    else:
        print("\nReliance is NOT yet justified:")
        for problem in failures:
            print(f" - {problem}")
        print("Check more leaves or ask an experienced grower before any costly step.")


def main():
    print("\nWHOM SHOULD A FARMER TRUST?")
    print("Chala Tilahun Kebaba | Gindeberet, Oromia, Ethiopia")
    try:
        while True:
            print()
            for key, (title, _) in SECTIONS.items():
                print(f"  {key}. {title}")
            print("  a. Read the whole proposal")
            print("  t. Try the three-condition test")
            print("  q. Quit")
            choice = input("Choose: ").strip().lower()
            if choice == "q":
                break
            if choice == "a":
                for section in SECTIONS.values():
                    show(*section)
            elif choice == "t":
                run_test()
            elif choice in SECTIONS:
                show(*SECTIONS[choice])
            else:
                print("Unknown choice. Try again.")
    except (KeyboardInterrupt, EOFError):
        print()
    print("Thank you for reading.")


if __name__ == "__main__":
    main()
