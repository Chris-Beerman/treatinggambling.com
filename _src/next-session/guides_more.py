"""Guides 2 to 5. Written as plain text and converted by T():
straight quotes become curly, [[text|url]] becomes a link, **text** becomes bold.
Every "my practice" step comes from Chris's interview notes (Dec 2, 2026).
"""
import re

WW = "/what-works"
NICE = "[[NICE|https://www.nice.org.uk/guidance/ng248]]"
KH = "[[Karlsson & Håkansson, 2018|https://pubmed.ncbi.nlm.nih.gov/30427214/]]"
ACT_BASIS = ("ACT itself has had few trials in gambling. Reviews of mindfulness-based programs report fewer urges and less "
             "gambling, but the studies are small ([[Maynard et al., 2018|https://doi.org/10.1177/1049731515606977]]; "
             "[[Tannous et al., 2026|https://doi.org/10.1556/2006.2025.00100]]).")
SRC_NICE = "[[NICE guideline NG248. Gambling-related harms: identification, assessment and management. 2025.|https://www.nice.org.uk/guidance/ng248]]"
SRC_KH = "[[Karlsson & Håkansson. Gambling disorder, increased mortality, suicidality, and associated comorbidity. *Journal of Behavioral Addictions*, 2018.|https://pubmed.ncbi.nlm.nih.gov/30427214/]]"
SRC_MAYNARD = "[[Maynard et al. Mindfulness-based approaches in the treatment of disordered gambling. *Research on Social Work Practice*, 2018.|https://doi.org/10.1177/1049731515606977]]"
SRC_TANNOUS = "[[Tannous et al. Mindfulness-based interventions for gambling disorder: a systematic review. *Journal of Behavioral Addictions*, 2026.|https://doi.org/10.1556/2006.2025.00100]]"


def T(s):
    out, prev = [], ""
    for ch in s:
        if ch == '"':
            out.append("&ldquo;" if (prev == "" or prev in " \n([") else "&rdquo;")
        elif ch == "'":
            out.append("&rsquo;")
        elif ch == "&":
            out.append("&amp;")
        elif ch == "å":
            out.append("&aring;")
        else:
            out.append(ch)
        prev = ch
    s = "".join(out)
    s = re.sub(r"\[\[(.+?)\|(.+?)\]\]", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<cite>\1</cite>", s)
    return s


def ul(items):
    return "<ul>" + "".join(f"<li>{T(i)}</li>" for i in items) + "</ul>"


def evbox(title, paras):
    return f'<div class="evbox"><h3>{T(title)}</h3>' + "".join(f"<p>{T(p)}</p>" for p in paras) + "</div>"


def P(*items):
    """Paragraphs: plain strings go through T(); ready-made HTML blocks pass through."""
    return [i if i.startswith("<") else T(i) for i in items]


def step(title, tag, body, basis):
    return dict(title=T(title), tag=tag, body=body, basis=T(basis))


# --------------------------------------------------------------------- guide 2

G2 = dict(
    slug="refusing-self-exclusion", n=2,
    title="A client who refuses self-exclusion",
    page_title="A Client Who Refuses Self-Exclusion: What to Do Next Session | Treating Gambling",
    desc=("What to do in the next session when a client wants to stop gambling but won't self-exclude: exploring the "
          "refusal, the barriers they will accept, and when it changes the level of care."),
    lede=T("Your client wants to stop gambling and won't self-exclude. Here is how I handle the next session without "
           "turning it into an argument, with each step marked as evidence or as my own practice."),
    case=P(
        "Denise is 46 and works in healthcare administration. She gambles mostly on video gaming terminals and online "
        "casino-style games. She sees the consequences and wants to stop. But she hears self-exclusion as an admission that "
        "she will never be able to control herself, and when it comes up she says no.",
        "**What to notice:** Denise is motivated to change and unwilling to give up access to gambling, both at once.",
    ),
    case_note="Denise is fictional. She is not a real client.",
    going_on=P(
        "Sometimes a person wants to stop gambling but isn't willing to give up the possibility of gambling. Those aren't the same thing.",
        "Refusal tells me something about the client's relationship with gambling. It can reflect ambivalence, attachment to "
        "gambling as a way of coping, overconfidence about control, or an unwillingness to give up the chance of winning the "
        "losses back. I don't read it automatically as denial or as a lack of motivation. I want to understand what keeping "
        "that door open does for her.",
        "The reasons I'd expect to hear:",
        ul(['"I should be able to control myself."', '"I don\'t want to give it up forever."',
            '"I might want to gamble recreationally someday."', '"I can just delete the apps."',
            '"I\'ll do it if I gamble again."', '"There are still ways I could gamble anyway."',
            '"I don\'t want to admit that it\'s gotten that bad."']),
        evbox("What the research adds", [
            "Refusing is common. Only about one in seven people with problem gambling has ever self-excluded. Reviews name "
            "complicated sign-up, shame and embarrassment, and programs that don't cover every venue as the main barriers "
            "([[Motka et al., 2018|https://pmc.ncbi.nlm.nih.gov/articles/PMC6376385/]]; "
            "[[Current Addiction Reports, 2023|https://link.springer.com/article/10.1007/s40429-023-00510-6]]).",
        ]),
    ),
    order_note=T("My aim in this session is to learn what the refusal means and to get real barriers in place anyway. "
                 "Winning the argument about self-exclusion is not the aim."),
    steps=[
        step("Explore the refusal before you answer it", "ev", P(
            "I explore the ambivalence and hold off on arguing with it. What would she be giving up by self-excluding? What is "
            "she afraid will happen if she can no longer gamble?",
            "I might ask: \"If you've decided you're not going to gamble, what would you lose by making it harder to gamble?\" "
            "The answer is often more useful clinically than another explanation of why self-exclusion helps.",
        ), f"This is motivational interviewing used for what it does well. {NICE} says to consider it for building commitment "
           f"to change. As a stand-alone treatment its evidence is [[thin or mixed|{WW}#mi]]."),
        step("Listen for willingness, not motivation", "me", P(
            "I talk about willingness more than motivation. A person can be willing to put a barrier in place without feeling "
            "motivated to. She doesn't need to feel ready to make a different decision.",
        ), "My practice."),
        step("Put in place the barriers she will accept", "ev", P(
            "If she won't self-exclude, I look for whatever meaningful barriers she is willing to use:",
            ul(["A temporary time-out.", "Removing apps and saved payment methods.", "Blocking gambling websites.",
                "Reducing access to money.", "Involving another person.", "Closing individual accounts."]),
            "I don't follow a rigid sequence. The barriers that matter most are the ones that match how this client actually "
            "gambles. I'm also clear with her that a time-out and deleted apps are not the same as self-exclusion. The "
            "[[Money-Access Plan|/tools/#money-access-plan]] holds what she agrees to.",
        ), f"{NICE} recommends discussing blocking software, self-exclusion, payment blocks and money-management arrangements. "
           f"The research: [[some evidence|{WW}#blocking]] for blocking access to gambling, and "
           f"[[thin or mixed evidence|{WW}#money]] for limiting access to money."),
        step("Plan around the person, not the product", "me", P(
            "Self-exclusion never covers everything. If a client excludes from sportsbooks and moves to options trading, "
            "prediction markets or video gaming terminals, the underlying behavior may not have changed.",
            "This is why financial safeguards matter so much. It's hard to block every form of gambling. Reducing access to "
            "money protects across products. In relapse prevention I also name the workarounds out loud: borrowed accounts, "
            "offshore sites, informal bets and other substitutes.",
        ), "My practice. The reasoning holds across products, but research on limiting access to money is thin."),
        step("Come back to it without making it a weekly fight", "me", P(
            "I revisit self-exclusion later. I don't want therapy to turn into a weekly argument about it.",
        ), "My practice."),
        step("When she is willing, do it in the session", "me", P(
            "When a client reaches the point of being willing, I use session time to get it done. I don't see much value in "
            "sending her home with instructions and hoping she's still willing that evening.",
        ), "My practice. It answers the barrier that reviews name most often, a complicated sign-up process. Self-exclusion "
           f"itself has [[some evidence|{WW}#blocking]] behind it, from observational studies."),
    ],
    extra=[
        (T("Should it be a condition of treatment?"), "me", P(
            "I don't make self-exclusion a universal condition of treatment. Ambivalence is part of what I'm treating. "
            "Requiring someone to resolve it before they can get treatment seems counterproductive.",
            "But if a client is having severe and escalating consequences while refusing every meaningful protection, I have "
            "to ask whether weekly outpatient therapy is an adequate level of care. That's a clinical judgment. It isn't a "
            "punishment for saying no.",
        ), T("Clinical judgment, not a research finding.")),
        (T("If you practice in Illinois"), None, P(
            "Here that means the Illinois Gaming Board's statewide Self-Exclusion Program and, where appropriate, the "
            "individual sportsbooks' own programs. The points that trip clients up:",
            ul(["Which gambling products are covered.", "How long the exclusion lasts.", "What happens to account balances.",
                "How reinstatement works.", "The difference between a temporary restriction and formal self-exclusion."]),
            "Video gaming terminals have been an important gap in the state program. In October 2026 the Gaming Board proposed "
            "a rule to bring the state's roughly 50,000 terminals into it through ID checks. As of December 2026 the rule had "
            "been proposed but was not yet in effect "
            "([[Capitol News Illinois|https://www.nprillinois.org/government-politics/2026-10-23/illinois-regulators-move-to-bring-video-gambling-under-self-exclusion-program]]). "
            "Clients need to know which protections are operating on the day they enroll.",
        ), None),
    ],
    mistake=T("Clinicians new to gambling turn ambivalence into a power struggle and stop exploring what gambling represents to the client."),
    words=[T(w) for w in [
        "If you've decided you're not going to gamble, what would you lose by making it harder to gamble?",
        "What would make it harder for you to gamble on your worst day?",
        "You don't need to feel ready to make a different decision.",
    ]],
    tools=[
        ("Money-Access Plan", "/tools/#money-access-plan", "for the barriers she will accept"),
        ("Trigger Map", "/tools/#trigger-map", "for how this client actually gambles"),
    ],
    sources=[T(s) for s in [
        "[[Motka et al. Who uses self-exclusion to regulate problem gambling? A systematic literature review. *Journal of Behavioral Addictions*, 2018.|https://pmc.ncbi.nlm.nih.gov/articles/PMC6376385/]]",
        "[[International prevalence of self-exclusion from gambling. *Current Addiction Reports*, 2023.|https://link.springer.com/article/10.1007/s40429-023-00510-6]]",
        SRC_NICE,
        "[[Illinois regulators move to bring video gambling under self-exclusion program. Capitol News Illinois, October 23, 2026.|https://www.nprillinois.org/government-politics/2026-10-23/illinois-regulators-move-to-bring-video-gambling-under-self-exclusion-program]]",
        "[[What works for gambling disorder|/what-works]]: my summaries of the research on blocking access, motivational interviewing and limiting access to money, with their sources.",
    ]],
)

# --------------------------------------------------------------------- guide 3

G3 = dict(
    slug="hidden-debt", n=3,
    title="A partner has discovered hidden debt",
    page_title="A Partner Has Discovered Hidden Gambling Debt: What to Do Next Session | Treating Gambling",
    desc=("What to do in the next session after a partner discovers hidden gambling debt: safety, suicide risk, "
          "supported financial disclosure and what to tell the partner."),
    lede=T("A spouse has just found the credit cards and the loan. Here is how I handle the session that follows, with each "
           "step marked as evidence or as my own practice."),
    case=P(
        "Aaron is 38, married, and works in a professional job. His wife, Leah, found several credit cards and a personal "
        "loan while getting their paperwork ready to refinance the house. She knew he bet on sports now and then. She didn't "
        "know how much.",
        "**What to notice:** Leah has just learned that her picture of their finances, and of her marriage, was wrong. The "
        "crisis is about more than money.",
    ),
    case_note="Aaron and Leah are fictional. They are not real clients.",
    going_on=P(
        "Three problems are usually happening at once: the gambling problem, the financial crisis and the relationship crisis. "
        "I don't expect to resolve the relationship in this session.",
        "My role is generally the individual client's therapist. With consent, I bring the partner into sessions for "
        "disclosure, education about gambling, financial safeguards and what to expect from recovery. When the relationship "
        "needs more than that, I prefer a separate couples therapist. The relationship gets its own treatment space, and my "
        "role stays clear.",
    ),
    order_note=T("Safety comes before disclosure, and disclosure comes before repair."),
    steps=[
        step("Establish safety and the facts", "me", P(
            "I want four answers. Is anyone unsafe right now? Is the gambling still going on? Which financial resources are at "
            "risk? What does the partner actually know?",
        ), "Clinical sequencing, not a research finding."),
        step("Ask about suicide directly", "ev", P(
            "I don't wait for the client to bring it up. Financial distress, shame, exposure and the fear of losing a "
            "relationship make this a particularly dangerous period.",
            "I assess suicidal thoughts, intent, plans, access to lethal means, previous attempts, substance use, acute "
            "stressors and available support. Depending on what I find, we build a safety plan together, I arrange added "
            "support and follow-up, we address access to lethal means, I involve support people, or I arrange an emergency "
            "psychiatric evaluation. An imminent safety concern isn't something to manage with another outpatient appointment.",
        ), f"{NICE} includes suicide risk and past attempts in the gambling assessment and calls for a safety plan when one is "
           "needed. In a Swedish register study, people diagnosed with gambling disorder had about 15 times the general "
           f"population's suicide rate ({KH})."),
        step("Check for coercion before any joint session", "ev", P(
            "When there are concerns about intimidation, domestic violence, financial abuse, coercive control or retaliation "
            "after disclosure, I assess safety and coercion privately before I arrange a joint disclosure. Safety takes "
            "priority. Joint sessions or unrestricted financial oversight may be inappropriate.",
        ), "In a meta-analysis, more than a third of people with problem gambling reported being victims of physical partner "
           "violence, and a similar share reported perpetrating it. Its authors call for routine screening in gambling treatment "
           "([[Dowling et al., 2016|https://pubmed.ncbi.nlm.nih.gov/25477014/]]). "
           f"{NICE} lists safeguarding in the assessment."),
        step("Support a full financial disclosure", "me", P(
            "The partner needs enough accurate information to make informed decisions about their own financial security and "
            "about the relationship. I want a disclosure to cover:",
            ul(["Outstanding debts and creditors.", "Hidden accounts and credit cards.", "Missing savings or retirement funds.",
                "Borrowed money and personal loans.", "Use of joint assets.", "Outstanding gambling-related obligations.",
                "Anything relevant that hasn't been verified yet."]),
            "Bank statements, credit reports and other records are better than memory. Urgent risks get disclosed promptly. A "
            "complete accounting can take longer, and what isn't known yet should be called unknown, not filled in with guesses.",
            "When a client wants to hold something back, I explore whether he's protecting his partner or protecting himself "
            "from his partner's reaction. Repeated discoveries of more hidden debt can damage the relationship more than one "
            "hard disclosure.",
        ), f"My practice. {NICE} asks for the financial impact and debts to be assessed. How to structure a disclosure to a "
           "partner is not something the research settles."),
        step("Tell the partner what support is, and what it isn't", "me", P(
            "Supporting someone's recovery is different from absorbing all the consequences of their gambling. Paying off the "
            "debt without dealing with access to gambling and money may only create more room to borrow.",
            "I encourage partners to understand their own financial exposure, protect essential funds, review shared "
            "liabilities and get independent financial or legal advice when they need it.",
            "Temporary financial oversight can help when it's consensual and clearly structured. The "
            "[[Family Money Agreement|/tools/#family-money-agreement]] is built for that. But I don't want the partner to become "
            "a full-time gambling investigator. Constantly checking a phone, a location and bank accounts is exhausting. The "
            "person with the gambling problem is responsible for making his own behavior transparent.",
        ), f"My practice. {NICE} says to offer partners help in their own right, alone or jointly. Research on programs for "
           f"family members is [[thin or mixed|{WW}#family]]."),
        step("Set two weeks of small, visible commitments", "me", P(
            "I want the client to make a series of small, observable commitments and follow through on them: attending "
            "treatment, putting financial safeguards in place, giving accurate financial information, disclosing urges or "
            "gambling episodes according to an agreed plan, and taking part in the financial recovery.",
            "I also discourage him from pressing his partner to forgive him, or to acknowledge his progress, after two weeks. "
            "Trust is rebuilt through accumulated evidence, not through a convincing apology.",
        ), "My practice."),
        step("Bring in the right professionals early", "me", P(
            "I like to involve financial professionals early when the debt is substantial or complicated:",
            ul(["[[GamFin|https://www.gamfin.org]], for financial counseling built around gambling.",
                "A nonprofit credit counselor, for consumer debt.",
                "An attorney, when bankruptcy, joint liabilities, possible criminal exposure or other legal questions are involved.",
                "A tax professional, when gambling or trading has created complicated tax obligations.",
                "A couples therapist, for the relationship itself.",
                "Gam-Anon or another family support resource, for a partner who feels isolated."]),
            "The therapist shouldn't try to be the client's financial advisor, accountant, attorney and couples therapist at the same time.",
        ), f"My practice. {NICE} recommends giving people information about debt services and financial help."),
    ],
    extra=[
        (T("If the partner wants to leave"), "me", P(
            "The partner has the right to leave the relationship. Recovery doesn't guarantee reconciliation.",
            "I help the client tolerate that possibility, so that his recovery doesn't turn into a negotiation for keeping his partner.",
        ), T("Clinical judgment, not a research finding.")),
    ],
    mistake=T("Clinicians new to gambling focus on communication and relationship repair before they have dealt with financial safety and suicide risk."),
    words=[T(w) for w in [
        "Trust is rebuilt through behavior.",
        "Stopping gambling and recovering financially are two different problems.",
        "Supporting someone's recovery is different from absorbing all the consequences of their gambling.",
    ]],
    tools=[
        ("Family Money Agreement", "/tools/#family-money-agreement", "for consensual, time-limited oversight"),
        ("Money-Access Plan", "/tools/#money-access-plan", "for the client&rsquo;s own safeguards"),
    ],
    sources=[T(s) for s in [
        SRC_NICE, SRC_KH,
        "[[Dowling et al. Problem gambling and intimate partner violence: a systematic review and meta-analysis. *Trauma, Violence & Abuse*, 2016.|https://pubmed.ncbi.nlm.nih.gov/25477014/]]",
        "[[What works for gambling disorder|/what-works]]: my summary of the research on family and partner involvement, with its sources.",
    ]],
)

# --------------------------------------------------------------------- guide 4

G4 = dict(
    slug="recreational-gambling", n=4,
    title="A client who wants to gamble recreationally again",
    page_title="A Client Who Wants to Gamble Recreationally Again: What to Do Next Session | Treating Gambling",
    desc=("What to do in the next session when a client in recovery wants to return to recreational gambling: what the "
          "research says about moderation, how to weigh the history and what to track."),
    lede=T("Nine months without a bet, and your client asks whether he can gamble socially. Here is how I handle that "
           "conversation, with each step marked as evidence or as my own practice."),
    case=P(
        "Jordan is 32 and works in technology. He hasn't bet on sports in nine months, and his finances have stabilized. He "
        "misses being part of the betting talk in his friend group. He believes his earlier gambling was mostly a response to "
        "stress that has since passed.",
        "**What to notice:** the question underneath is whether Jordan misses betting or misses the social life around it.",
    ),
    case_note="Jordan is fictional. He is not a real client.",
    going_on=P(
        "Sometimes the wish to gamble recreationally is really a wish to feel normal again.",
        "My starting position: I don't assume that everyone who has had gambling problems needs lifelong abstinence. But the "
        "more established the gambling disorder, the less comfortable I am recommending moderation. Abstinence is the safest "
        "recommendation for someone with an established gambling disorder.",
        evbox("What the research says", [
            f"{NICE} says abstinence is typically the aim of treatment, agreed between the practitioner and the person.",
            "A small Australian study followed women in CBT who chose their own goal. Those who chose controlled gambling "
            "improved about as much as those who chose abstinence, and the authors called the finding preliminary "
            "([[Dowling et al., 2009|https://doi.org/10.1007/s10899-009-9116-1]]). In an Australian community survey, nearly "
            "all recoveries from pathological gambling happened without abstinence "
            "([[Slutske et al., 2010|https://pmc.ncbi.nlm.nih.gov/articles/PMC2975751/]]).",
            "Very few studies have looked closely at goal choice ([[Stea et al., 2015|https://doi.org/10.1007/s10899-014-9461-6]]). "
            "These studies describe groups. They can't tell you whether the client in front of you can moderate.",
        ]),
    ),
    order_note=T("I answer the question with curiosity first and a clear recommendation second. The decision stays with the client."),
    steps=[
        step("Get curious before you answer", "ev", P(
            "Why does he want to go back? What would recreational gambling add to his life? What has changed since he had "
            "problems? What evidence does he have that this attempt would be different?",
            "I also want to know whether he misses gambling itself, or misses excitement, social connection, competition or "
            "having something to look forward to.",
        ), f"{NICE} says the aim of treatment should be agreed with the person, and that other personal goals should be discussed."),
        step("Weigh the history", "me", P(
            "These make moderation a less viable goal:",
            ul(["Repeated unsuccessful attempts to moderate.", "Chasing losses.", "Significant debt.", "Deception.",
                "Rapid escalation.", "Switching from one gambling product to another."]),
            "The type of gambling matters too. An activity that offers continuous chances to bet is different from an "
            "occasional social one. And a period of abstinence is not evidence that someone has developed the ability to moderate.",
        ), "Clinical judgment. The research on who can moderate is too thin to give a rule."),
        step("Give your recommendation, and leave the decision with him", "me", P(
            "I'm most reluctant to support moderation for people who have repeatedly been unable to stop, who have had severe "
            "financial or relationship consequences, or who kept gambling despite substantial harm.",
            "I acknowledge that he is responsible for his own decisions. I might say: \"I can't tell you what you're allowed "
            "to do, but I can tell you what I think is clinically advisable based on what you've told me about your history.\"",
            "I don't need the client to agree with every recommendation for therapy to stay useful.",
        ), "My practice."),
        step("Find what the gambling was for", "me", P(
            "This is where ACT helps. What experience is he trying to get through gambling? Excitement? Competition? Relief "
            "from boredom? Social connection? A sense of accomplishment? An escape from work or family stress?",
            "Then we look at how he might pursue those experiences in ways that fit the life he wants. Telling a person who "
            "loves gambling to take up gardening isn't going to address what he's looking for. The replacement has to serve a "
            "meaningful function.",
        ), "My practice. " + ACT_BASIS),
        step("If moderation is on the table, set the terms in advance", "me", P(
            "I could consider working toward moderation with someone whose gambling problems are less severe, who has shown "
            "behavioral control and who isn't experiencing significant ongoing harm. I wouldn't set an arbitrary abstinence "
            "period after which someone is automatically ready to gamble again.",
            "Any moderation goal needs:",
            ul(["Limits defined in advance.", "Spending he can afford.", "No borrowing.", "No chasing.", "No concealment.",
                "Clear criteria for ending the experiment."]),
            "Not being able to keep those limits is meaningful clinical information. I would not recommend testing moderation "
            "in someone with an established pattern of severe gambling disorder just because he has put together a period of abstinence.",
        ), "My practice. The treatment studies of controlled-gambling goals were small and let people choose their own goal."),
        step("If he goes ahead anyway, keep working and keep track", "me", P(
            "I continue working with him. I don't want a disagreement about goals to become another reason he conceals his gambling.",
            "I track how often he gambles, the time spent, money deposited and lost, whether the limits held, preoccupation, "
            "emotional reactions to losses, chasing, concealment, and the effects on relationships and work. I also ask how "
            "much mental energy gambling takes up outside the time he is actually gambling.",
            "Someone can stay inside a financial limit and still be back in a compulsive relationship with gambling.",
        ), f"My practice. {NICE} takes the same line on relapse: it is not shameful, and people need follow-up and a fast way back into treatment."),
    ],
    extra=[
        (T("Sports without betting"), "me", P(
            "I individualize this. Some clients can watch sports without much difficulty. Others find that watching a game is "
            "almost inseparable from betting on it, particularly early in recovery.",
            "Temporary distance from sports may help. That can include dropping betting podcasts, fantasy sports, odds "
            "notifications and group chats. Eventually some people reconnect with sports as fans.",
            "I ask them to notice whether they're enjoying the game or calculating what they would have won.",
        ), T("My practice.")),
    ],
    mistake=T("Clinicians new to gambling mistake a period of abstinence for evidence that someone has developed the ability to moderate."),
    words=[T(w) for w in [
        "I can't tell you what you're allowed to do, but I can tell you what I think is clinically advisable based on what you've told me about your history.",
        "The goal isn't to never think about gambling again.",
        "You can have an urge without doing anything about it.",
    ]],
    tools=[
        ("Urge Log", "/tools/#urge-log", "for tracking what happens if he goes ahead"),
        ("Trigger Map", "/tools/#trigger-map", "for the friends, the group chat and game days"),
    ],
    sources=[T(s) for s in [
        SRC_NICE,
        "[[Dowling, Smith & Thomas. A preliminary investigation of abstinence and controlled gambling as self-selected goals of treatment for female pathological gambling. *Journal of Gambling Studies*, 2009.|https://doi.org/10.1007/s10899-009-9116-1]]",
        "[[Slutske et al. Pathological gambling recovery in the absence of abstinence. *Addiction*, 2010.|https://pmc.ncbi.nlm.nih.gov/articles/PMC2975751/]]",
        "[[Stea, Hodgins & Fung. Abstinence versus moderation goals in brief motivational treatment for pathological gambling. *Journal of Gambling Studies*, 2015.|https://doi.org/10.1007/s10899-014-9461-6]]",
        SRC_MAYNARD, SRC_TANNOUS,
    ]],
)

# --------------------------------------------------------------------- guide 5

G5 = dict(
    slug="compulsive-trading", n=5,
    title="A client who has replaced gambling with compulsive trading",
    page_title="A Client Who Replaced Gambling With Compulsive Trading: What to Do Next Session | Treating Gambling",
    desc=("What to do in the next session when a client in gambling recovery has moved into compulsive options or crypto "
          "trading: the markers, the boundaries and the barriers that work without self-exclusion."),
    lede=T("Your client stopped betting and started trading options and crypto. He calls it investing. Here is how I handle "
           "the next session, with each step marked as evidence or as my own practice."),
    case=P(
        "Sam is 35 and an engineer. He struggled with sports betting and excluded himself from the sportsbooks. Since then he "
        "has moved into short-term options trading and cryptocurrency. He spends hours researching markets and sees himself as "
        "financially sophisticated. He doesn't connect trading with his gambling recovery, because he believes informed "
        "decisions make it a different thing.",
        "**What to notice:** the behavior has changed its appearance and its justification. Its psychological function may not have changed.",
    ),
    case_note="Sam is fictional. He is not a real client.",
    going_on=P(
        "It often comes up almost in passing. The client reports that he has stopped gambling, and that he now spends a lot of "
        "time trading stocks, options or cryptocurrency. He may call it investing, a side hustle, financial education or a "
        "possible source of income. The socially acceptable language of investing makes the behavior harder to recognize, for "
        "the client and for the people around him.",
        "Gambling products shouldn't be treated as isolated problems. Someone who stops sports betting and starts trading "
        "options compulsively may have changed the product without changing the behavior.",
        evbox("What the research says", [
            "Surveys link the two. Among 795 US gamblers who also held investments, more frequent trading went with higher "
            "scores on a problem gambling scale ([[Mosenhauer et al., 2021|https://pmc.ncbi.nlm.nih.gov/articles/PMC8997227/]]). In a "
            "representative sample of Dutch retail investors, 4.4% met criteria for compulsive gambling in the financial markets, and "
            "they favored day trading, derivatives and leveraged products "
            "([[Cox et al., 2020|https://doi.org/10.1016/j.jbankfin.2019.105709]]). Cryptocurrency trading is tied to problem "
            "gambling as well ([[Delfabbro et al., 2021|https://pubmed.ncbi.nlm.nih.gov/34171583/]]).",
            "These studies show an association. They don't test treatment, and compulsive trading is not a distinct DSM-5-TR diagnosis.",
        ]),
    ),
    order_note=T("I don't argue about the label. I look at what the trading does for him, and then at what would make it safer."),
    steps=[
        step("Compare the two by function", "me", P(
            "I don't find it productive to argue about whether trading is technically gambling. I compare the behaviors by "
            "what they do. How does he feel before placing a trade? What happens emotionally when he loses? When he wins? How "
            "much time does he spend thinking about it? What happens when he tries to stop?",
        ), "My practice."),
        step("Look for the markers", "me", P(
            "I'm interested in his relationship with trading, not the fact that he takes part in financial markets. My markers:",
            ul(["Chasing losses.", "Escalating financial risk.", "Frequent or compulsive price checking.",
                "An inability to disengage from the markets.", "Using leverage or borrowed money impulsively.",
                "Trading mainly for emotional stimulation.", "Concealing losses or account activity.",
                "Neglecting work, sleep or relationships.", "Repeated unsuccessful attempts to cut back.",
                "Taking more risk after losses.", "Fantasies about one trade solving his financial problems.",
                "No interest in slower, less stimulating ways to invest."]),
            "Researching trades and understanding markets doesn't rule out compulsive behavior.",
        ), "My practice. Most of these mirror the DSM-5-TR criteria for gambling disorder, applied to trading. That is a clinical framework, not a validated test."),
        step("Ask the long-term question", "me", P(
            "I sometimes ask: \"If this is primarily about building wealth, how would you feel about moving the money into a "
            "diversified, long-term investment strategy and not looking at it every day?\"",
            "His reaction can be revealing.",
        ), "My practice."),
        step("Use gambling criteria as a framework, not as a diagnosis", "me", P(
            "Gambling screens and the DSM-5-TR gambling disorder criteria give me a useful structure for the conversation. I "
            "explore preoccupation, escalating risk, unsuccessful efforts to stop, chasing, deception, relying on others for "
            "money and functional impairment.",
            "I wouldn't present a reworded PGSI, or any other adapted gambling screen, as a validated instrument for trading "
            "addiction. I also consider whether the behavior is tied to mania or hypomania, ADHD, substance use, anxiety or "
            "another psychiatric condition.",
        ), f"No screening tool has been validated for trading. {NICE} says coexisting conditions may need treatment alongside the gambling or before it."),
        step("Stop the speculation and keep the investing", "me", P(
            "For someone with a significant history of gambling disorder who has moved into compulsive trading, I generally "
            "recommend stopping active speculative trading. I separate that from long-term investing. I don't want him to "
            "conclude that recovery means he can never have a retirement plan or own investments.",
            "Possible boundaries:",
            ul(["No options.", "No leverage.", "No day trading.", "No short-term cryptocurrency speculation.",
                "No frequent discretionary changes to investments."]),
            "Automated contributions, diversified long-term investments and professional management may be appropriate "
            "alternatives. The specific financial decisions belong with a qualified financial professional.",
        ), "My practice."),
        step("Build barriers where there is no self-exclusion", "me", P(
            "Brokerage accounts are hard because there is generally nothing like comprehensive gambling self-exclusion. What I look at:",
            ul(["Closing speculative trading accounts.", "Turning off options and margin privileges.", "Removing trading apps.",
                "Blocking trading websites.", "Turning off market notifications.", "Reducing the money available for speculation."]),
            "A financial advisor, or formally authorized financial oversight, adds another barrier. I avoid informal password "
            "sharing as the main solution. It creates security and account-authorization problems, and it doesn't reliably "
            "keep someone out. The [[Money-Access Plan|/tools/#money-access-plan]] lists brokerage and crypto accounts for this reason.",
        ), f"My practice. It extends what is recommended for gambling, [[blocking access|{WW}#blocking]] and "
           f"[[limiting money|{WW}#money]], to trading. Research has not tested these barriers for trading."),
        step("Bring in financial professionals", "me", P(
            "Financial professionals are especially valuable here. A client may have legitimate retirement accounts, "
            "investments and tax obligations that shouldn't be disrupted impulsively in the name of recovery. I want him to "
            "have a financial plan that doesn't need his constant participation in the market.",
            "An accountant may be needed when there is heavy trading activity or a complicated tax liability. A "
            "[[financial advisor|/financial-advisors]] can help set a sustainable investment strategy. Whether the partner is "
            "involved depends on financial exposure, consent, and the nature and safety of the relationship.",
        ), "My practice."),
    ],
    extra=[],
    mistake=T("Clinicians new to gambling accept the client's description of the behavior as investing without examining its psychological function."),
    words=[T(w) for w in [
        "If this is primarily about building wealth, how would you feel about moving the money into a diversified, long-term investment strategy and not looking at it every day?",
        "You can have an urge without doing anything about it.",
        "What would make it harder for you to gamble on your worst day?",
    ]],
    tools=[
        ("Money-Access Plan", "/tools/#money-access-plan", "it lists brokerage and crypto accounts"),
        ("Trigger Map", "/tools/#trigger-map", "price alerts are on the checklist"),
        ("Urge Log", "/tools/#urge-log", "it covers urges to trade as well as to bet"),
    ],
    sources=[T(s) for s in [
        "[[Mosenhauer, Newall & Walasek. The stock market as a casino: associations between stock market trading frequency and problem gambling. *Journal of Behavioral Addictions*, 2021.|https://pmc.ncbi.nlm.nih.gov/articles/PMC8997227/]]",
        "[[Cox, Kamolsareeratana & Kouwenberg. Compulsive gambling in the financial markets: evidence from two investor surveys. *Journal of Banking & Finance*, 2020.|https://doi.org/10.1016/j.jbankfin.2019.105709]]",
        "[[Delfabbro et al. Cryptocurrency trading, gambling and problem gambling. *Addictive Behaviors*, 2021.|https://pubmed.ncbi.nlm.nih.gov/34171583/]]",
        SRC_NICE,
        "[[What works for gambling disorder|/what-works]]: my summaries of the research on blocking access and limiting access to money, with their sources.",
    ]],
)

MORE = [G2, G3, G4, G5]
