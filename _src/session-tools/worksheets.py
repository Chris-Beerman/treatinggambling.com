"""Content for the four session-tool worksheets. Each worksheet is a list of pages (HTML strings).

Edit the wording here, then run build.py to regenerate the PDFs.
"""

AUTHOR = "Chris Beerman, MSW, LCSW, CADC, PCGC"
SITE = "treatinggambling.com"
VERSION = "Version 1, December 2026"

MARK = "".join(f'<i{" class=on" if on else ""}></i>' for on in (1, 0, 1, 0, 1, 0, 1, 0, 0))

HELP = ("<b>Help any time:</b> National Problem Gambling Helpline, 1-800-MY-RESET (1-800-697-3738). "
        "<b>Thinking about suicide?</b> Call or text 988.")

LICENSE = (f"&copy; 2026 Chris Beerman. Free to copy, share and adapt with credit, under Creative Commons Attribution 4.0 "
           f"(creativecommons.org/licenses/by/4.0). {VERSION}. A working tool to use with a qualified clinician. "
           f"It is not a diagnosis and not a substitute for treatment.")


def B(width):
    """An inline fill-in blank."""
    return f'<span class="blank" style="width:{width}"></span>'


def lines(n):
    return '<div class="lines">' + "<i></i>" * n + "</div>"


def checks(items, cols=2):
    lis = "".join(f'<li><span class="cb"></span><span>{t}</span></li>' for t in items)
    return f'<ul class="checks c{cols}">{lis}</ul>'


def grid(cls, headers, rows, grow=True):
    """A bordered grid. headers: list of (label, sub). rows: list of lists of cell HTML."""
    ncol = len(headers)
    out = []
    for i, (label, sub) in enumerate(headers):
        end = " end" if i == ncol - 1 else ""
        out.append(f'<div class="th{end}">{label}{f"<em>{sub}</em>" if sub else ""}</div>')
    for r, row in enumerate(rows):
        for i, cell in enumerate(row):
            c = []
            if i == ncol - 1:
                c.append("end")
            if r == len(rows) - 1:
                c.append("last")
            out.append(f'<div class="{" ".join(c)}">{cell}</div>')
    return f'<div class="grid {cls}{" grow" if grow else ""}">{"".join(out)}</div>'


def lab(text):
    return f'<span class="lab"><span class="cb"></span><span>{text}</span></span>'


def page(title, n, total, body, fill=True):
    name = ('<div class="ws-fill"><span>Name or initials<i style="width:1.7in"></i></span>'
            '<span>Date<i style="width:1in"></i></span></div>') if fill else ""
    return f"""<section class="page">
<header class="ws-head">
  <div class="ws-brand"><span class="mk" aria-hidden="true">{MARK}</span><b>Treating Gambling</b><span>Session tools</span></div>
  {name}
</header>
<div class="ws-body">
{body}
</div>
<footer class="ws-foot">
  <p class="ws-help">{HELP}</p>
  <div class="ws-credit"><div><b>{AUTHOR}</b> &middot; {SITE}</div><span>{title} &middot; page {n} of {total}</span></div>
  <p class="ws-lic">{LICENSE}</p>
</footer>
</section>"""


# ---------------------------------------------------------------- 1. Urge log

def urge_log():
    t = "Urge Log"
    p1 = f"""<h1>Urge Log</h1>
<p class="lede">An urge is a wave. It builds, peaks and passes, often within 20 to 30 minutes, whether or not you bet. Add a row every time you notice an urge to bet, gamble or trade, even a small one, and even if you gave in. An honest log with slips on it is more useful than a clean one.</p>
{grid("log", [
    ("Day and time", ""),
    ("Where I was", "And who I was with"),
    ("What set it off", "Something I saw, felt or thought"),
    ("Strength", "0 to 10"),
    ("What I did", "Waited, left, told someone, bet"),
    ("Did I gamble?", "If yes: how much, how long"),
    ("Minutes until it eased", ""),
], [[""] * 7 for _ in range(8)])}
<p class="scale"><b>Strength:</b> 0 = no urge &nbsp;&middot;&nbsp; 5 = hard to think about anything else &nbsp;&middot;&nbsp; 10 = the strongest urge I&rsquo;ve had</p>"""

    p2 = f"""<h1>Urge Log <small>Weekly review</small></h1>
<p class="lede">Go through the week&rsquo;s log together in session. You&rsquo;re looking for patterns: when urges come, what starts them and what gets you through.</p>
<div class="review">
  <div>
    <div class="q"><p>When did urges show up most? (days, times of day)</p>{lines(2)}</div>
    <div class="q"><p>What set them off most often?</p>{lines(2)}</div>
    <div class="q"><p>What helped an urge pass?</p>{lines(2)}</div>
    <div class="q"><p>What made urges stronger or harder to ride out?</p>{lines(2)}</div>
    <div class="q"><p>One change I&rsquo;ll make this week so gambling is harder to get to:</p>{lines(2)}</div>
  </div>
  <div>
    <div class="box tint">
      <h2>When an urge hits</h2>
      <ol class="plan">
        <li><strong>Name it.</strong> &ldquo;This is an urge. It will pass whether I bet or not.&rdquo;</li>
        <li><strong>Get away from the bet.</strong> Put the phone in another room or hand it to someone. Step away from the screen.</li>
        <li><strong>Wait 20 minutes.</strong> Set a timer. Move: walk, shower, eat something.</li>
        <li><strong>Tell someone.</strong> Text or call:<br>{B("1.45in")} or {B("1.45in")}</li>
        <li><strong>Write it down.</strong> Add the row once it has passed.</li>
      </ol>
    </div>
    <div class="tally">
      <div>Urges this week</div><div>Times I rode it out</div><div>Times I gambled</div><div>Strongest urge (0 to 10)</div>
    </div>
    <div class="q" style="margin-top:11pt"><p>To bring up next session:</p>{lines(4)}</div>
  </div>
</div>"""
    return t, "land", [page(t, 1, 2, p1), page(t, 2, 2, p2)]


# -------------------------------------------------------------- 2. Trigger map

def trigger_map():
    t = "Trigger Map"

    def box(title, items):
        return f'<div class="box"><h3>{title}</h3>{checks(items)}{lines(2)}</div>'

    p1 = f"""<h1>Trigger Map</h1>
<p class="lede">A trigger is anything that makes gambling more likely: a time, a place, a feeling, a person, something on your phone. You can&rsquo;t plan for a trigger you haven&rsquo;t named. Check the ones that fit and add your own on the lines.</p>
<div class="sec grow">
<div class="tg">
{box("Money", ["Payday", "A bill I can&rsquo;t cover", "A win", "A loss I want back", "Cash or credit in reach", "A refund or bonus"])}
{box("Times and places", ["Late at night", "Home alone", "The commute", "Breaks at work", "Game days", "Alone with my phone"])}
{box("Feelings", ["Bored", "Stressed", "Lonely", "Angry or resentful", "Down or hopeless", "Excited or celebrating"])}
{box("People", ["Friends who bet", "A group chat", "An argument at home", "Questions about money", "Keeping it secret", "Feeling left out"])}
{box("Phone and media", ["App notifications", "Free-bet offers", "Odds on the broadcast", "Picks on social media", "Market or crypto alerts", "Texts from betting sites"])}
{box("Alcohol and other substances", ["Drinking", "Cannabis", "Stimulants", "Hungover", "Others around me using", "Not sleeping"])}
</div>
</div>
<div class="sec">
<h2>My top three</h2>
<p class="hint">For each one, choose a plan. <strong>Remove it:</strong> block, delete, unsubscribe, self-exclude. <strong>Avoid it:</strong> change the route, the routine or the company. <strong>Prepare for it:</strong> decide now what you&rsquo;ll do and who you&rsquo;ll tell.</p>
{grid("top3", [("Trigger", ""), ("How often", ""), ("Risk, 0 to 10", ""), ("My plan: remove it, avoid it or prepare for it", "")], [[""] * 4 for _ in range(3)], grow=False)}
</div>"""

    def step(n, name, prompt):
        return f'<div class="step"><div class="k"><b>{n}</b><span>{name}</span></div><div class="v"><p class="hint">{prompt}</p>{lines(2)}</div></div>'

    p2 = f"""<h1>Trigger Map <small>One time, step by step</small></h1>
<p class="lede">Pick one recent time you gambled or came close. Go through it slowly, one step at a time. The point is to find the earliest place the chain could have been broken.</p>
<div class="sec grow">
<div class="chain">
{step(1, "The setup", "Where was I? What day and time? Who was around? How was the day going?")}
{step(2, "The trigger", "What happened right before the urge started?")}
{step(3, "The thought", "What did I tell myself? (&ldquo;Just one.&rdquo; &ldquo;I&rsquo;ll win it back.&rdquo; &ldquo;I&rsquo;ve earned this.&rdquo;)")}
{step(4, "The feeling", f"What did I feel, and where in my body? &nbsp;Urge strength 0 to 10: {B('.45in')}")}
{step(5, "The action", "What did I do? How much money? How long?")}
{step(6, "Right after", "How did I feel in the first few minutes?")}
{step(7, "Later", "What did it cost by the next day? (money, mood, sleep, trust)")}
</div>
</div>
<div class="sec">
<h2>Breaking the chain</h2>
<div class="two">
  <div><p class="hint">The earliest step where I could have done something different:</p><div class="line"></div><div class="line"></div></div>
  <div><p class="hint">What would make that easier next time (a block, a barrier, a person):</p><div class="line"></div><div class="line"></div></div>
</div>
</div>"""
    return t, "port", [page(t, 1, 2, p1), page(t, 2, 2, p2)]


# -------------------------------------------------------- 3. Money-access plan

def money_access_plan():
    t = "Money-Access Plan"
    sources = [
        "Paycheck or direct deposit", "Checking account", "Savings",
        "Credit cards", "Cash advances", "Venmo, Cash App, PayPal",
        "Apple Pay or Google Pay", "Betting or casino balances", "Brokerage or crypto accounts",
        "Payday, title or app loans", "Buy now, pay later", "Borrowing from family or friends",
        "Retirement accounts", "Selling or pawning things", "Money I handle for work or others",
    ]
    barriers = [
        "Ask each bank and card company to block gambling payments.",
        "Take saved cards out of my phone wallet, browser and apps.",
        "Delete payment apps, or lower their limits.",
        f"Lower my daily ATM and debit limits to ${B('.6in')}",
        "Turn off cash advances and lower my credit limits.",
        "Move savings where I can&rsquo;t reach it quickly.",
        f"Send my paycheck to: {B('1.8in')}",
        f"Carry no more than ${B('.6in')} in cash.",
        f"Give {B('1.1in')} view-only access or alerts.",
        "Freeze my credit at Equifax, Experian and TransUnion.",
        "Cash out and close betting, casino and trading accounts.",
    ]
    p1 = f"""<h1>Money-Access Plan</h1>
<p class="lede">Gambling runs on fast money. This plan puts time and people between you and money you can&rsquo;t afford to lose. It&rsquo;s a safety step, not a punishment, and it has a review date. <strong>Don&rsquo;t write account numbers, PINs or passwords on this sheet.</strong></p>
<div class="sec">
<h2><span class="n">1</span>Where the money comes from</h2>
<p class="hint">Check every way money has reached gambling, or could.</p>
{checks(sources + [f"Other: {B('1.3in')}"], cols=3)}
</div>
<div class="sec grow">
<h2><span class="n">2</span>Barriers I&rsquo;m putting in place</h2>
{grid("barriers", [("Barrier", "Check each one you&rsquo;re doing"), ("Details", "Limit, date done, who is helping, where it&rsquo;s going")], [[lab(b), ""] for b in barriers])}
</div>"""

    p2 = f"""<h1>Money-Access Plan <small>Page 2</small></h1>
<div class="sec">
<h2><span class="n">3</span>My money helper (optional)</h2>
<p class="fillp">Someone I trust who agrees to help for now: {B("2.4in")}</p>
<p class="hint" style="margin-top:2pt">They will:</p>
<div class="inl"><span><span class="cb"></span>Hold my cards</span><span><span class="cb"></span>See my accounts</span><span><span class="cb"></span>Give me my spending money</span><span><span class="cb"></span>Be the second yes on bigger spending</span></div>
<p class="note">They are not agreeing to lend me money, pay off gambling debts or keep secrets for me.</p>
</div>
<div class="sec">
<h2><span class="n">4</span>Money I can spend freely</h2>
<p class="fillp">${B(".7in")} every {B("1in")}, which I get by {B("1.6in")} on {B("1in")} (day).</p>
</div>
<div class="sec">
<h2><span class="n">5</span>The 24-hour rule</h2>
<p class="fillp">For anything over ${B(".7in")} that isn&rsquo;t in this plan, I wait 24 hours and tell {B("1.7in")} first.</p>
</div>
<div class="sec">
<h2><span class="n">6</span>Unexpected money</h2>
<p class="fillp">If money shows up that isn&rsquo;t in this plan (a bonus, a refund, a gift, an old account balance), I will:</p>
<div class="line" style="height:17pt"></div>
</div>
<div class="sec grow">
<h2><span class="n">7</span>Weak spots</h2>
<p class="hint">Be honest. If I wanted to get around this plan, how would I do it?</p>
{grid("weak", [("How I could get around it", ""), ("What we&rsquo;ll do about it", "")], [["", ""] for _ in range(3)])}
</div>
<div class="sec">
<h2><span class="n">8</span>Review</h2>
<p class="fillp">We&rsquo;ll review this plan on {B("1.3in")}. Until then it only changes in session, never in the middle of an urge.</p>
<div class="sign" style="grid-template-columns:1.6fr .7fr 1.6fr .7fr">
  <div>My signature</div><div>Date</div><div>Money helper (if any)</div><div>Date</div>
</div>
</div>"""
    return t, "port", [page(t, 1, 2, p1), page(t, 2, 2, p2, fill=False)]


# ---------------------------------------------------- 4. Family money agreement

def family_money_agreement():
    t = "Family Money Agreement"
    p1 = f"""<h1>Family Money Agreement</h1>
<p class="lede">A written agreement about money between someone who is stopping gambling and a partner or family member, for a set time. It protects the household and takes the daily money argument off the table. Fill it in together, ideally in session.</p>
<div class="sec box tint parties">
This agreement is between {B("2.6in")} (the person stopping gambling)<br>
and {B("2.6in")} (partner or family member).<br>
It starts on {B("1.3in")} and we will review it on {B("1.3in")}.
</div>
<div class="sec grow" style="flex:.55">
<h2><span class="n">1</span>What gets paid first</h2>
<p class="hint">The bills and needs we&rsquo;re protecting: housing, utilities, food, childcare, insurance, minimum debt payments.</p>
{lines(2)}
</div>
<div class="sec grow" style="flex:1.6">
<h2><span class="n">2</span>Who handles what, for now</h2>
{grid("who", [("Money", ""), ("Our agreement", "")], [
    ["Paychecks and deposits go to", ""],
    ["Bills are paid by", ""],
    ["Savings is kept", ""],
    ["Credit and debit cards are held by", ""],
    ["Spending money", f"${B('.6in')} every {B('.8in')}, given by {B('1.2in')}"],
])}
</div>
<div class="sec">
<h2><span class="n">3</span>Staying open</h2>
<p class="fillp">We&rsquo;ll look at the accounts together every {B("1.1in")} for no more than {B(".5in")} minutes.</p>
<p class="fillp">{B("1.6in")} will share:</p>
<div class="inl"><span><span class="cb"></span>Bank and card statements</span><span><span class="cb"></span>A current credit report</span><span><span class="cb"></span>The full list of debts, by {B(".9in")}</span></div>
</div>"""

    stop = [
        f"Tell {B('1in')} within 24 hours if I gamble, borrow or open new credit.",
        "Keep my blocks and self-exclusion in place.",
        "Hand over unexpected money (a bonus, a refund, a gift, old account balances).",
        "Not ask for extra money in the middle of an urge.",
        "Answer questions about money honestly.",
        f"Other: {B('2.2in')}",
    ]
    fam = [
        "Give the agreed spending money on time, without a lecture.",
        "Not use money to punish or reward.",
        "Stick to the checks agreed here, and talk before adding new ones.",
        "Keep this between us unless we both agree to tell someone.",
        "Get support for myself too: my own counseling, <span style='white-space:nowrap'>Gam-Anon</span> or another group.",
        f"Other: {B('2.2in')}",
    ]

    def commit(items):
        return '<ul class="commit">' + "".join(f'<li><span class="cb"></span><span>{i}</span></li>' for i in items) + "</ul>"

    p2 = f"""<h1>Family Money Agreement <small>Page 2</small></h1>
<div class="sec">
<h2><span class="n">4</span>Gambling debts</h2>
<p class="fillp">The full list of debts will be written down and shared by {B("1.2in")}.</p>
<p class="note" style="font-size:9.5pt">Debts get paid back on a plan, over time. No lump-sum bailouts and no new loans to cover gambling debts unless we&rsquo;ve talked it through in session first.</p>
</div>
<div class="sec">
<h2><span class="n">5</span>What each of us agrees to</h2>
<div class="two">
  <div class="box"><h3>The person stopping gambling</h3>{commit(stop)}</div>
  <div class="box"><h3>The partner or family member</h3>{commit(fam)}</div>
</div>
</div>
<div class="sec">
<h2><span class="n">6</span>If there&rsquo;s a slip</h2>
<p class="note" style="font-size:9.5pt">A slip doesn&rsquo;t cancel this agreement. Within 24 hours, the person who gambled tells the other person and the therapist. We make no big decisions that day. We bring it to the next session and fix the barrier that failed.</p>
</div>
<div class="sec grow">
<h2><span class="n">7</span>Handing things back</h2>
<p class="hint">Control goes back in steps as trust is rebuilt. At each review we decide what goes back next.</p>
{grid("back", [("Step", ""), ("What gets handed back", ""), ("When (a date or a milestone)", "")], [[str(i), "", ""] for i in (1, 2, 3)])}
</div>
<div class="sec">
<p class="note" style="font-size:9.5pt"><strong>Either of us can pause this agreement and ask for a session if it stops feeling safe or fair.</strong></p>
<div class="sign" style="grid-template-columns:1.4fr .6fr 1.4fr .6fr">
  <div>Person stopping gambling</div><div>Date</div><div>Partner or family member</div><div>Date</div>
</div>
<p class="small">This is a working agreement, not a legal document. For debts or property in both names, consider talking with a nonprofit credit counselor or an attorney.</p>
</div>"""
    return t, "port", [page(t, 1, 2, p1), page(t, 2, 2, p2, fill=False)]


WORKSHEETS = {
    "gambling-urge-log": urge_log,
    "gambling-trigger-map": trigger_map,
    "gambling-money-access-plan": money_access_plan,
    "family-money-agreement": family_money_agreement,
}
