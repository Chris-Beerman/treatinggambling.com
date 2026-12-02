"""Content for the "next session" guides. One dict per guide.

Tags: "ev" = evidence-supported (research or a national guideline), "me" = Chris's own practice.
Every step carries a "basis" line that says exactly what the tag rests on.
"""

WW = "/what-works"
NICE = '<a href="https://www.nice.org.uk/guidance/ng248">NICE</a>'

GUIDES = [
    dict(
        slug="chasing-losses",
        n=1,
        title="A client who keeps chasing losses",
        page_title="A Client Who Keeps Chasing Losses: What to Do Next Session | Treating Gambling",
        desc=("What to do in the next session when a client keeps chasing gambling losses: containment, "
              "closing the money route, the win-it-back belief and when to step up care."),
        lede=("Your client lost, went back to win it back and lost more. Here is how I run the next session, "
              "with each step marked as evidence or as my own practice."),
        case=[
            "Marcus is 29 and works in logistics. He started with small football bets with friends. Over time that became "
            "live betting, bets on sports he doesn&rsquo;t follow and a fresh deposit after every loss. He now carries "
            "credit card debt and believes one big win could wipe it out. Last week he lost, deposited again the same "
            "night and lost that too.",
            "<strong>What to notice:</strong> Marcus no longer bets for entertainment. He bets for financial and emotional relief.",
        ],
        case_note="Marcus is fictional. He is not a real client.",
        going_on=[
            "The function of the gambling has changed. At first the person gambled to win money, have fun or feel excitement. "
            "Now they gamble to relieve the distress that gambling itself created. Researchers call this loss-chasing and treat "
            "it as a central feature of gambling disorder. It shows up inside a session, as bigger and faster bets after a loss, "
            "and between sessions, as coming back another day to get even.",
            "I say it to clients this way: &ldquo;You&rsquo;re using the thing that created the problem to try to solve the "
            "problem. Every time it makes the problem worse, it also makes you feel like you need to do more of it.&rdquo;",
        ],
        order_note=(
            "The order below is deliberate: safety, then money and access, then beliefs. A person can understand every "
            "cognitive distortion in gambling and still lose a paycheck that evening. Insight is useful, but it doesn&rsquo;t "
            "protect someone who is emotionally activated. The ordering is my practice, not a research finding."
        ),
        steps=[
            dict(
                title="Contain before you explore", tag="me",
                body=["I start with three questions. Is he still gambling? Can he still get to money? Is there a financial or "
                      "psychiatric crisis right now? I want to learn what happened without making him feel he&rsquo;s confessing to me."],
                basis="Clinical sequencing, not a research finding.",
            ),
            dict(
                title="Ask about suicide directly", tag="ev",
                body=["A chase that ends in a heavy loss is a dangerous moment. I ask about suicidal thoughts in plain words, "
                      "whether or not he looks low, and we make a safety plan if the answer is yes."],
                basis=(f"{NICE} includes suicide risk in the gambling assessment, calls for a safety plan when one is needed and "
                       "notes that a relapse can lead to self-harm or suicide. In a Swedish register study, people diagnosed with "
                       'gambling disorder had about 15 times the general population&rsquo;s suicide rate '
                       '(<a href="https://pubmed.ncbi.nlm.nih.gov/30427214/">Karlsson &amp; H&aring;kansson, 2018</a>).'),
            ),
            dict(
                title="Go back to before the first bet", tag="ev",
                body=["Once the situation is stable, we work backward through the decisions that led to the chase. I&rsquo;m as "
                      "interested in what happened before the first bet as in what happened after the loss. Page 2 of the "
                      '<a href="/tools/#trigger-map">Trigger Map</a> is built for this.'],
                basis=(f'This is the functional analysis at the center of <a href="{WW}#cbt">CBT</a>, the best-supported treatment '
                       f"for gambling disorder. {NICE} asks for relapse-prevention work on triggers in every course of CBT."),
            ),
            dict(
                title="Close the route the money took, the same day", tag="ev",
                body=["I look at how the money became available. Was it a credit card, a personal loan, a paycheck, savings or a "
                      "new betting site? Whatever route let him gamble gets closed. Depending on the route, that can mean:",
                      "<ul><li>Self-excluding from more platforms.</li><li>Cutting back access to spending money for now.</li>"
                      "<li>Removing saved payment methods.</li><li>Lowering withdrawal and transfer limits where the bank allows it.</li>"
                      "<li>Freezing credit so new accounts are harder to open.</li><li>Bringing a trusted person into financial accountability.</li>"
                      "<li>Installing gambling-blocking software.</li></ul>",
                      "I want the changes made that day, and not handed out as homework for next week. The "
                      '<a href="/tools/#money-access-plan">Money-Access Plan</a> holds the result.'],
                basis=(f"{NICE} recommends discussing blocking software, self-exclusion, payment blocks and money-management "
                       f'arrangements. The research is thinner than the recommendation: <a href="{WW}#blocking">some evidence</a> for '
                       f'blocking access to gambling, and <a href="{WW}#money">thin or mixed evidence</a> for limiting access to money.'),
            ),
            dict(
                title="Take on &ldquo;I can win it back&rdquo;", tag="ev",
                body=["With barriers in place, I work on the belief. The money that&rsquo;s gone is gone whether he places another "
                      "bet or not. The only financial decision he can still influence is the next one."],
                basis=(f'Testing gambling beliefs is a core technique in <a href="{WW}#cbt">CBT</a>. CBT has good evidence at the end '
                       "of treatment and less certain evidence at follow-up."),
            ),
            dict(
                title="Separate the thought from the bet", tag="me",
                body=["I also use acceptance and commitment therapy (ACT). A client doesn&rsquo;t have to change a thought, or get "
                      "rid of it, to stop acting on it. I tell him: &ldquo;You can have the thought that you need to win your money "
                      "back without placing another bet.&rdquo;",
                      "The same goes for urges. The urge isn&rsquo;t the problem. His relationship with the urge is."],
                basis=('ACT itself has had few trials in gambling. Reviews of mindfulness-based programs report fewer urges and less '
                       'gambling, but the studies are small (<a href="https://doi.org/10.1177/1049731515606977">Maynard et al., 2018</a>; '
                       '<a href="https://doi.org/10.1556/2006.2025.00100">Tannous et al., 2026</a>).'),
            ),
            dict(
                title="Split the debt from the gambling", tag="me",
                body=["Stopping gambling and recovering financially are two different problems, and they need different solutions. "
                      "Clients tell me that stopping means accepting years of debt. I answer that continuing to gamble doesn&rsquo;t "
                      "remove that possibility. It adds the possibility of much more debt for much longer.",
                      "Then I offer a legitimate alternative: financial counseling, a debt management plan and sometimes a bankruptcy "
                      'consultation. <a href="https://www.gamfin.org">GamFin</a> is a financial counseling service built for people '
                      "harmed by gambling. A workable plan makes abstinence feel financially survivable."],
                basis=(f"{NICE} recommends giving people information about debt services and financial help. Financial counseling "
                       "as a part of gambling treatment has had little research."),
            ),
            dict(
                title="Agree on the rule for the next loss", tag="me",
                body=["Before he leaves, we agree on what he does the next time he loses.",
                      '<div class="rule"><p><strong>The first hour.</strong> No more bets. No more deposits. No borrowing. No trying to '
                      "fix the money by gambling. Get physically away from the gambling and contact someone who knows about the problem.</p>"
                      "<p><strong>The first 24 hours.</strong> Keep those restrictions. Work out what money is still there and protect "
                      "the essentials. Make no impulsive financial decisions. If a bill is urgent, get help with it; don&rsquo;t ignore it.</p></div>",
                      "The goal isn&rsquo;t to solve the debt in 24 hours. The goal is to get through 24 hours without creating more gambling debt."],
                basis=(f"My practice. It puts the relapse planning {NICE} asks for into a form a client can use in the moment."),
            ),
        ],
        extra=[
            ("When to step up care", "me", [
                "I get more concerned when a client:",
                "<ul><li>Repeatedly loses money needed for basic living expenses.</li><li>Borrows to gamble.</li>"
                "<li>Gets around the financial restrictions.</li><li>Is getting worse psychiatrically.</li>"
                "<li>Can&rsquo;t interrupt the gambling despite wanting to stop.</li></ul>",
                "Then I consider more frequent sessions, added recovery support, family involvement with the client&rsquo;s consent, "
                "a psychiatric evaluation or a higher level of care.",
                "Suicidal thinking, severe depression and mania change the conversation immediately. The dollar amount alone "
                "shouldn&rsquo;t set the level of care. What matters more is whether the person can stay safe and interrupt the behavior.",
            ], (f"Clinical judgment. {NICE} supports the general direction: coexisting conditions may need treatment alongside the "
                "gambling or before it, and people who lapse may need added treatment or support.")),
        ],
        mistake=("Clinicians new to gambling spend too long challenging irrational beliefs before they deal with access to money."),
        words=[
            "You do not need to win it back.",
            "You&rsquo;re using the thing that created the problem to try to solve the problem.",
            "What would make it harder for you to gamble on your worst day?",
            "Stopping gambling and recovering financially are two different problems.",
        ],
        tools=[
            ("Money-Access Plan", "/tools/#money-access-plan", "for closing the money route"),
            ("Trigger Map", "/tools/#trigger-map", "page 2, for walking back through the chase"),
            ("Urge Log", "/tools/#urge-log", "for the week after"),
        ],
        sources=[
            '<a href="https://pubmed.ncbi.nlm.nih.gov/37648042/">Banerjee et al. Behavioural expressions of loss-chasing in gambling: a systematic scoping review. <cite>Neuroscience &amp; Biobehavioral Reviews</cite>, 2023.</a>',
            '<a href="https://www.nice.org.uk/guidance/ng248">NICE guideline NG248. Gambling-related harms: identification, assessment and management. 2025.</a>',
            '<a href="https://pubmed.ncbi.nlm.nih.gov/30427214/">Karlsson &amp; H&aring;kansson. Gambling disorder, increased mortality, suicidality, and associated comorbidity. <cite>Journal of Behavioral Addictions</cite>, 2018.</a>',
            '<a href="https://doi.org/10.1177/1049731515606977">Maynard et al. Mindfulness-based approaches in the treatment of disordered gambling. <cite>Research on Social Work Practice</cite>, 2018.</a>',
            '<a href="https://doi.org/10.1556/2006.2025.00100">Tannous et al. Mindfulness-based interventions for gambling disorder: a systematic review. <cite>Journal of Behavioral Addictions</cite>, 2026.</a>',
            '<a href="/what-works">What works for gambling disorder</a>: my summaries of the research on CBT, blocking access and limiting access to money, with their sources.',
        ],
    ),
]
