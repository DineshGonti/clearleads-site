# -*- coding: utf-8 -*-
"""Page content + copy for ClearLeads. Consumed by build.py."""
import json
import build as b
from build import (page, cta_band, faq_block, faq_schema, arrow, ICONS,
                   SERVICES, svc_icon_html, BOOK, SITE, NAME)

A = arrow()

# Extra researched content merged into blog posts and service pages (build/extras/).
import os as _os
_EXTRAS = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "extras")
def _extra(name):
    f = _os.path.join(_EXTRAS, name)
    return open(f, encoding="utf-8").read() if _os.path.exists(f) else ""
SVC_EXTRA = json.loads(_extra("services.json") or "{}")

# Google Calendar appointment-scheduling links
BOOKING_SHORT = "https://calendar.app.google/ekFZtyoitgpTGzr76"          # share link (fallback / new tab)
# Web3Forms access key (free; create at web3forms.com with dinesh@clearleads.co). Public by design.
# Empty = contact form falls back to opening a pre-filled email.
FORM_KEY = "39812cf9-94d8-4fe9-9ff4-a69d749381f9"

BOOKING_EMBED = ("https://calendar.google.com/calendar/appointments/schedules/"
                 "AcZssZ2k0CcngsQ0ek_qTaUksoCg_WhFP6xUWLB4DQu1311QrXJwOXfeRKrS2BgzW6-McB2SrTyoujIT?gv=true")  # embeddable

# ------------------------------------------------------------------
# Reusable sections
# ------------------------------------------------------------------
def logos_strip():
    items = ["Appointment setting", "AI agentic SDRs", "Cold email", "LinkedIn outreach",
             "Lead lists", "Web scraping", "Data extraction", "Database reactivation", "Outbound setup"]
    run = "".join(f'<span>{t}</span><i aria-hidden="true">✱</i>' for t in items)
    return f'''<section class="ticker" aria-label="What we do">
  <div class="ticker-track"><div class="ticker-run">{run}</div><div class="ticker-run" aria-hidden="true">{run}</div></div>
</section>'''

def stat_band(dark=True, items=None):
    items = items or [
        ("~14 days", "From kickoff to live outreach"),
        ("Every reply", "Read and handled by our team"),
        ("Weekly", "Numbers call and written report"),
        ("No lock-in", "Month-to-month after the ramp"),
    ]
    cls = "bg-navy" if dark else "bg-soft"
    cells = "".join(
        f'<div class="stat"><div class="num">{n}</div><div class="lbl">{l}</div></div>'
        for n, l in items
    )
    return f'''<section class="{cls}"><div class="container"><div class="stats">{cells}</div></div></section>'''

def process_steps(prefix=""):
    steps = [
        ("Map your ICP & offer", "We define your ideal customer profile, sharpen your positioning, and build a targeted prospect list of decision-makers who fit."),
        ("Build the outbound engine", "We set up dedicated sending infrastructure, warm inboxes, write channel-specific copy, and configure LinkedIn, all engineered for the inbox, not the spam folder."),
        ("Launch & book meetings", "Sequences go live across email and LinkedIn. We handle every reply, qualify interest, and book meetings straight onto your calendar."),
        ("Optimise & scale", "We report weekly on real numbers, A/B test messaging and lists, and scale what converts so your pipeline keeps compounding."),
    ]
    cells = ""
    for i, (t, d) in enumerate(steps, 1):
        cells += f'<div class="step"><div class="n">{i:02d} /</div><h3>{t}</h3><p>{d}</p></div>'
    return f'''<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">How it works</span>
      <h2>From zero to booked meetings in four steps</h2>
      <p>A transparent, done-for-you system. You approve the strategy; we run the machine and fill your calendar.</p></div>
    <div class="steps grid-4">{cells}</div>
    <div class="center mt-3"><a href="{prefix}how-it-works.html" class="btn btn-ghost">See the full process {A}</a></div>
  </div>
</section>'''

def testimonial_row():
    fit = ["You sell to other businesses and can name your buyer: title, company size, industry.",
           "You have a proven offer and someone who can run and close sales calls.",
           "Your deal size makes a few extra qualified meetings a month worth real money.",
           "You want pipeline or clean data without hiring and ramping an SDR team."]
    nofit = ["You sell to consumers (B2C) rather than businesses.",
             "You can't yet describe who your ideal customer is.",
             "You want guaranteed results in week one, with no ramp or testing.",
             "Your product is very low-ticket and sold without a sales conversation."]
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return f'''<section class="bg-soft">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Fit</span><h2>Who we're a fit for, and who we're not</h2>
      <p>Outbound works brilliantly for some businesses and poorly for others. We'd rather tell you up front.</p></div>
    <div class="fit-grid">
      <div class="fit yes"><h3>A strong fit if</h3><ul class="checks">{li(fit)}</ul></div>
      <div class="fit no"><h3>Probably not a fit if</h3><ul class="xs">{li(nofit)}</ul></div>
    </div>
  </div>
</section>'''

def engagement_models(prefix=""):
    models = [
        ("01", "Managed outbound", "Monthly",
         "We run the whole engine: data, AI agents, email and LinkedIn outreach, reply handling and booking. Month-to-month after the initial ramp.",
         "appointment-setting.html", "Appointment setting"),
        ("02", "Data project", "One-off or scheduled",
         "Verified lead lists built to your ICP, or custom scrapers that turn websites into clean, structured data. Delivered to your CRM or sheets.",
         "lead-lists.html", "Lead lists & data"),
        ("03", "System setup", "One-time build",
         "We build your outbound machine (domains, inboxes, warm-up, lists, sequences) and hand it over with docs and training.",
         "outbound-system-setup.html", "Outbound system setup"),
    ]
    cells = "".join(f'''<a class="model card" href="{prefix}{href}" style="text-decoration:none">
        <span class="idx">{n} /</span><span class="when">{when}</span><h3>{t}</h3><p>{d}</p>
        <span class="learn">{link} {A}</span></a>''' for n, t, when, d, href, link in models)
    return f'''<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Working together</span><h2>Three ways to work with us</h2>
      <p>Every engagement is scoped on a call. You get a fixed quote and a realistic forecast before anything starts.</p></div>
    <div class="grid grid-3">{cells}</div>
  </div>
</section>'''

def why_us():
    items = [
        ("shield", "No long lock-in", "Month-to-month after an initial ramp. We earn the renewal with booked meetings, not contracts."),
        ("chart", "Transparent reporting", "A live dashboard and a weekly numbers call. You see every send, reply, and meeting. No black box."),
        ("target", "Only qualified meetings", "We book prospects that match your ICP and show real intent. No-shows and junk leads don't count."),
        ("bolt", "Live in ~14 days", "Infrastructure, copy, and lists ready in two weeks, not the two months an in-house build takes."),
    ]
    cells = ""
    for ico, t, d in items:
        cells += f'''<div class="card"><div class="ico">{ICONS[ico]}</div><h3>{t}</h3><p>{d}</p></div>'''
    return f'''<section>
  <div class="container">
    <div class="section-head"><span class="eyebrow">Why ClearLeads</span><h2>The outbound partner that acts like it's on your team</h2>
      <p>Everything is built to book qualified meetings and prove it with numbers you can trust.</p></div>
    <div class="grid grid-4">{cells}</div>
  </div>
</section>'''

def related_services(current):
    others = [s for s in SERVICES if s[0] != current][:3]
    cells = ""
    for slug, title, desc, _ in others:
        cells += f'''<a class="card" href="{slug}.html" style="text-decoration:none">
          {svc_icon_html(slug)}<h3>{title}</h3><p>{desc}</p>
          <span class="learn">Explore {A}</span></a>'''
    return f'''<section class="bg-soft">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Related services</span><h2>Build a complete outbound system</h2></div>
    <div class="grid grid-3">{cells}</div>
  </div>
</section>'''

def svc_grid():
    """All service cards plus a closing call-to-action card, so the 3-column grid is always full."""
    cards = ""
    for n, (slug, title, desc, flag) in enumerate(SERVICES, 1):
        tag = ('<span class="flag-tag">Flagship</span>' if flag else
               '<span class="flag-tag">New</span>' if slug in b.NEW_SERVICES else '')
        cls = "card svc flag" if flag else "card svc"
        cards += f'''<a class="{cls}" href="{slug}.html" style="text-decoration:none">
          <div class="svc-top">{svc_icon_html(slug)}<span class="svc-n">{n:02d} /</span></div>
          {tag}<h3>{title}</h3><p>{desc}</p>
          <span class="learn">Learn more {A}</span></a>'''
    cards += f'''<a class="card svc svc-cta" href="{BOOK}" style="text-decoration:none">
          <span class="svc-n">30-min call</span>
          <h3>Not sure where to start?</h3>
          <p>Tell us your goal on a 30-minute call. We'll recommend the right mix of services and give you a realistic forecast.</p>
          <span class="btn btn-primary">Book a call {A}</span></a>'''
    return cards

def goal_explorer():
    goals = [
        ("calendar", "Book more sales meetings", "appointment-setting", "Appointment Setting",
         "We find decision-makers that match your ICP, run email and LinkedIn outreach, handle every reply and put qualified meetings on your calendar.",
         [("Live in", "~14 days"), ("Channels", "Email + LinkedIn"), ("No-shows", "Replaced free")]),
        ("bot", "Scale outreach with AI", "ai-sdr", "AI Agentic SDR",
         "AI agents research each prospect, write personalised messages and follow up around the clock, with our team reviewing campaigns and handling real conversations.",
         [("Works", "24/7"), ("Personalised", "Per prospect"), ("Oversight", "Human-reviewed")]),
        ("list", "Get a clean lead list", "lead-lists", "Lead List Building & Data",
         "Verified, targeted prospect lists built to your ICP, with the fields your team needs, ready to load into your CRM or sequencer.",
         [("Built to", "Your ICP"), ("Emails", "Verified"), ("Format", "CRM-ready")]),
        ("database", "Pull data from websites", "web-scraping", "Data Extraction & Web Scraping",
         "Custom scrapers that turn public websites into clean, structured data, delivered once or on a schedule.",
         [("Output", "Clean, structured"), ("Delivery", "One-off or scheduled"), ("Sources", "Public websites")]),
        ("refresh", "Revive old leads", "database-reactivation", "Database Reactivation",
         "Fresh, relevant sequences that turn the cold and forgotten contacts already in your CRM back into conversations.",
         [("Starts from", "Your CRM"), ("New data", "Not needed"), ("Goal", "Warm replies")]),
    ]
    chips, panels = "", ""
    for i, (ico, goal, slug, svc, desc, facts) in enumerate(goals):
        sel = "true" if i == 0 else "false"
        chips += (f'<button type="button" class="goal-chip" role="tab" id="goal-tab-{i}" aria-controls="goal-panel-{i}" '
                  f'aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">'
                  f'<span class="gi">{ICONS[ico]}</span>{goal}</button>')
        fx = "".join(f'<div class="gf"><span>{k}</span><b>{v}</b></div>' for k, v in facts)
        hidden = "" if i == 0 else " hidden"
        panels += (f'<div class="goal-panel" role="tabpanel" id="goal-panel-{i}" aria-labelledby="goal-tab-{i}"{hidden}>'
                   f'<div class="goal-main"><div class="ico">{ICONS[ico]}</div><div>'
                   f'<span class="eyebrow">Recommended service</span>'
                   f'<h3>{svc}</h3><p>{desc}</p>'
                   f'<a class="btn btn-primary" href="{slug}.html">Explore {svc} {A}</a></div></div>'
                   f'<div class="goal-facts">{fx}</div></div>')
    script = """<script>
(function(){
  var tabs=[].slice.call(document.querySelectorAll('.goal-chip'));
  function pick(t,focus){
    tabs.forEach(function(x){
      var on=x===t; x.setAttribute('aria-selected',on); x.tabIndex=on?0:-1;
      var p=document.getElementById(x.getAttribute('aria-controls')); p.hidden=!on;
      if(on){p.classList.remove('swap'); void p.offsetWidth; p.classList.add('swap');}
    });
    if(focus) t.focus();
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){pick(t);});
    t.addEventListener('keydown',function(e){
      var d=(e.key==='ArrowRight'||e.key==='ArrowDown')?1:(e.key==='ArrowLeft'||e.key==='ArrowUp')?-1:0;
      if(d){e.preventDefault(); pick(tabs[(i+d+tabs.length)%tabs.length],true);}
    });
  });
})();
</script>"""
    return (f'<section class="goal-sec"><div class="container">'
            f'<div class="section-head"><span class="eyebrow">Find your fit</span><h2>What do you need right now?</h2>'
            f'<p>Pick a goal and see the service built for it.</p></div>'
            f'<div class="goal-chips" role="tablist" aria-label="Goals">{chips}</div>'
            f'<div class="goal-box">{panels}</div></div></section>\n' + script)


# ------------------------------------------------------------------
# HOME
# ------------------------------------------------------------------
def build_home():
    svc_cards = svc_grid()

    faqs = [
        ("What does a B2B lead generation agency actually do?",
         "<p>A B2B lead generation agency runs outbound prospecting on your behalf: building targeted lists, writing and sending cold email and LinkedIn messages, and booking qualified sales meetings directly onto your calendar. ClearLeads owns the full top-of-funnel so your closers spend their time selling, not prospecting.</p>"),
        ("How is a “qualified meeting” defined?",
         "<p>A qualified meeting is a scheduled call with a decision-maker who matches your ideal customer profile and has expressed genuine interest in your offer. We agree the qualification criteria with you up front, and no-shows within our control are replaced free.</p>"),
        ("How quickly will I see booked meetings?",
         "<p>Most clients are live within 14 days and see their first booked meetings inside the first 2–4 weeks, once inbox warm-up and sequencing hit full volume. Pipeline compounds from there as we optimise messaging and lists.</p>"),
        ("Do I need long-term contracts?",
         "<p>No. After an initial ramp period we operate month-to-month. We'd rather keep your business by booking meetings than by locking you into a contract.</p>"),
        ("Do you offer data services as well as lead generation?",
         "<p>Yes. Alongside outreach, we deliver data on its own: <a href='lead-lists.html'>verified lead lists</a> built to your ICP, and <a href='web-scraping.html'>custom data extraction and web scraping</a> that turns any public website into clean, structured data, delivered once or on a schedule.</p>"),
        ("Do you use AI in your outreach?",
         "<p>Yes. Our <a href='ai-sdr.html'>AI agentic SDR</a> service uses AI agents to research prospects, personalise messages, and follow up around the clock, while our team reviews every campaign and handles the real conversations. You get AI scale with human judgment where it counts.</p>"),
        ("Which industries do you work with?",
         "<p>We focus on B2B companies with a defined ICP and a real sales motion: SaaS, agencies, professional services, recruiting, and B2B services. If you sell to other businesses and know who your buyer is, outbound can work for you.</p>"),
    ]
    body = f'''
<section class="hero hero-dark">
  <div class="container hero-inner">
    <div class="hero-grid">
      <div>
        <span class="eyebrow on-dark">Agentic Lead Generation &amp; Data Services</span>
        <h1>Book more qualified sales meetings <span class="grad">without hiring an SDR team</span></h1>
        <p class="hero-sub">One outbound system: clean data, AI agents that research and write, and people who handle every reply. ClearLeads finds your buyers, reaches them on email and LinkedIn, and puts qualified meetings on your calendar. You show up and close.</p>
        <div class="hero-cta">
          <a href="{BOOK}" class="btn btn-primary btn-lg">Book a call {A}</a>
          <a href="results.html" class="btn btn-ghost on-dark btn-lg">See the results</a>
        </div>
        <div class="hero-trust"><span class="dot"></span> Live in ~14 days <span class="dot"></span> No long lock-in <span class="dot"></span> No-shows replaced free</div>
      </div>
      <div class="hero-card">
        <svg class="hero-flow" role="img" aria-label="Prospects flow through AI agents and outreach onto your calendar" viewBox="0 0 340 150">
          <defs>
            <linearGradient id="cl-g" x1="0" x2="1"><stop offset="0" stop-color="#C6F432"/><stop offset="1" stop-color="#E8FF9A"/></linearGradient>
          </defs>
          <path id="cl-p1" d="M42 98 C 80 44, 122 34, 170 46" fill="none" stroke="url(#cl-g)" stroke-width="2.2" stroke-dasharray="5 7" class="flow-dash"/>
          <path id="cl-p2" d="M170 46 C 218 34, 260 44, 298 98" fill="none" stroke="url(#cl-g)" stroke-width="2.2" stroke-dasharray="5 7" class="flow-dash"/>
          <path d="M42 98 C 120 132, 220 132, 298 98" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="1.5"/>
          <circle r="4.5" fill="#fff"><animateMotion dur="2.6s" repeatCount="indefinite"><mpath href="#cl-p1"/></animateMotion></circle>
          <circle r="4.5" fill="#fff"><animateMotion dur="2.6s" begin="1.3s" repeatCount="indefinite"><mpath href="#cl-p1"/></animateMotion></circle>
          <circle r="4.5" fill="#C6F432"><animateMotion dur="2.6s" begin=".6s" repeatCount="indefinite"><mpath href="#cl-p2"/></animateMotion></circle>
          <circle r="4.5" fill="#C6F432"><animateMotion dur="2.6s" begin="1.9s" repeatCount="indefinite"><mpath href="#cl-p2"/></animateMotion></circle>
          <!-- prospects -->
          <circle cx="42" cy="98" r="17" fill="#1E1E1E" stroke="#C6F432" stroke-width="1.5"/>
          <path d="M35 93h14M35 98h14M35 103h9" stroke="#fff" stroke-width="2" stroke-linecap="round"/>
          <!-- AI agent (pulsing) -->
          <circle cx="170" cy="46" r="20" fill="none" stroke="#E8FF9A" stroke-opacity=".5"><animate attributeName="r" values="20;32;20" dur="2.4s" repeatCount="indefinite"/><animate attributeName="stroke-opacity" values=".6;0;.6" dur="2.4s" repeatCount="indefinite"/></circle>
          <circle cx="170" cy="46" r="20" fill="url(#cl-g)"/>
          <rect x="161" y="40" width="18" height="13" rx="3.5" fill="none" stroke="#0B0B0B" stroke-width="2"/>
          <path d="M170 40v-4" stroke="#0B0B0B" stroke-width="2" stroke-linecap="round"/>
          <circle cx="166" cy="46.5" r="1.6" fill="#0B0B0B"/><circle cx="174" cy="46.5" r="1.6" fill="#0B0B0B"/>
          <!-- calendar -->
          <circle cx="298" cy="98" r="17" fill="#1E1E1E" stroke="#C6F432" stroke-width="1.5"/>
          <path d="M291 99l5 5 10-10" stroke="#C6F432" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
          <text x="42" y="134" text-anchor="middle" font-size="12" font-family="Inter, sans-serif" fill="#B5B5B0">Prospects</text>
          <text x="170" y="88" text-anchor="middle" font-size="12" font-family="Inter, sans-serif" fill="#B5B5B0">AI agents + team</text>
          <text x="298" y="134" text-anchor="middle" font-size="12" font-family="Inter, sans-serif" fill="#B5B5B0">Your calendar</text>
          <rect x="226" y="6" width="96" height="24" rx="12" fill="rgba(198,244,50,.16)" stroke="rgba(198,244,50,.45)"/>
          <text x="274" y="22" text-anchor="middle" font-size="11.5" font-weight="700" font-family="Inter, sans-serif" fill="#C6F432">Reply handled</text>
          <text x="8" y="20" font-size="8.5" letter-spacing="1" font-family="'JetBrains Mono', monospace" fill="#7A7A75">LIST · VERIFIED</text>
          <text x="170" y="104" text-anchor="middle" font-size="8.5" letter-spacing="1" font-family="'JetBrains Mono', monospace" fill="#7A7A75" class="hud-blink">AGENT 03 · RESEARCHING</text>
        </svg>
        <div class="cap">Example · how booked meetings land</div>
        <div class="row"><div class="who"><div class="avatar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></div><div><b>VP Sales</b><small>B2B SaaS · 50–200 staff</small></div></div><span class="pill booked">Booked</span></div>
        <div class="row"><div class="who"><div class="avatar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></div><div><b>Head of Operations</b><small>Logistics · Mid-market</small></div></div><span class="pill booked">Booked</span></div>
        <div class="row"><div class="who"><div class="avatar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></div><div><b>CFO</b><small>Fintech · Series B</small></div></div><span class="pill booked">Booked</span></div>
        <div class="row"><div class="who"><div class="avatar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg></div><div><b>IT Director</b><small>HR Tech · Enterprise</small></div></div><span class="pill booked">Booked</span></div>
      </div>
    </div>
  </div>
</section>

{logos_strip()}

<section>
  <div class="container narrow">
    <div class="section-head left"><span class="eyebrow">What we do</span><h2>Qualified meetings and clean data, delivered for you</h2></div>
    <p class="answer"><strong>ClearLeads is an agentic lead generation and data services company for B2B teams.</strong> We combine AI agents with human strategists to build targeted prospect lists, extract and clean data from any website, run cold email and LinkedIn outreach from your brand, handle every reply, and schedule interested decision-makers directly onto your calendar, so your team can focus entirely on closing revenue.</p>
  </div>
</section>

{stat_band()}

{goal_explorer()}

<section class="bg-soft">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Services</span><h2>Everything you need to fill the pipeline</h2>
      <p>Start with appointment setting, or plug in individual services to strengthen the outbound system you already run.</p></div>
    <div class="grid grid-3">{svc_cards}</div>
  </div>
</section>

{process_steps()}

<section class="bg-navy">
  <div class="container">
    <div class="split">
      <div class="txt">
        <span class="eyebrow on-dark">Reporting</span>
        <h2>We report the numbers that actually matter</h2>
        <p>No vanity metrics. Every week you get the real sends, replies and meetings, plus what we're changing next. You see everything we see.</p>
        <a href="results.html" class="btn btn-primary mt-1">See how we report {A}</a>
      </div>
      <div class="panel">
        <div class="cap rep-cap">Your weekly report includes</div>
        <div class="metric-row"><span class="k">Prospects contacted</span><span class="v sm">By channel</span></div>
        <div class="metric-row"><span class="k">Replies and positive replies</span><span class="v sm">With examples</span></div>
        <div class="metric-row"><span class="k">Meetings booked and held</span><span class="v sm">With notes</span></div>
        <div class="metric-row"><span class="k">Inbox and deliverability health</span><span class="v sm">Checked weekly</span></div>
        <div class="metric-row"><span class="k">Tests running and next steps</span><span class="v sm">Agreed on the call</span></div>
      </div>
    </div>
  </div>
</section>

{why_us()}
{engagement_models()}
{testimonial_row()}
{faq_block(faqs)}
{cta_band()}
'''
    page("index.html",
         "ClearLeads | Agentic Lead Generation & Data Services for B2B",
         "Book qualified B2B sales meetings without hiring an SDR team. AI agents research and write, people handle every reply. Clean data too. Book a 30-minute call.",
         body, schemas=[faq_schema(faqs)], canonical=f"{SITE}/")

# ------------------------------------------------------------------
# SERVICES OVERVIEW
# ------------------------------------------------------------------
def build_services():
    cards = svc_grid()
    faqs = [
        ("What's the difference between appointment setting and lead generation?",
         "<p>Lead generation is the broad practice of finding and engaging potential buyers. Appointment setting is the outcome-focused end of it: qualifying those prospects and booking them as sales meetings. ClearLeads does both, but we're measured on meetings booked, not leads collected.</p>"),
        ("Can I buy just one service, like lead lists?",
         "<p>Yes. Lead list building and data is a popular standalone entry point. You can also add cold email, LinkedIn, or database reactivation individually, or combine them into a full outbound system.</p>"),
        ("Do you replace or complement our in-house SDRs?",
         "<p>Either. Many clients use us as their entire outbound engine; others use us to add capacity, test new segments, or cover channels their SDRs don't run. We integrate with your CRM and calendar either way. See <a href='blog/outsourced-sdr-vs-in-house.html'>Outsourced SDR vs in-house SDR</a> for a cost comparison.</p>"),
    ]
    body = f'''
<section class="hero">
<div class="container crumb"><a href="./">Home</a> / Services</div>
  <div class="container hero-inner" style="padding-top:48px">
    <div class="narrow">
      <span class="eyebrow">Services</span>
      <h1>Agentic lead generation &amp; data services</h1>
      <p class="lede mt-1">AI-powered outbound and data services for B2B teams. Pick the flagship appointment-setting offer, add AI SDRs, lead lists, or custom data extraction, and assemble the exact system your pipeline needs.</p>
      <div class="hero-cta mt-2"><a href="{BOOK}" class="btn btn-primary btn-lg">Book a call {A}</a>
        <a href="how-it-works.html" class="btn btn-ghost btn-lg">How it works</a></div>
    </div>
  </div>
</section>
<section>
  <div class="container narrow">
    <p class="answer"><strong>ClearLeads offers outsourced sales development and appointment-setting services for B2B companies.</strong> Our services span appointment setting, done-for-you cold email, LinkedIn outreach, verified lead-list building, database reactivation, and one-time outbound system setup, delivered as a managed service and measured on qualified meetings booked.</p>
  </div>
</section>
<section class="section-tight">
  <div class="container"><div class="grid grid-3">{cards}</div></div>
</section>
{stat_band(dark=False)}
{why_us()}
{faq_block(faqs)}
{cta_band()}
'''
    page("services.html",
         "Agentic Lead Generation & Data Services | ClearLeads",
         "Appointment setting, AI SDRs, cold email, LinkedIn outreach, lead lists, web scraping and database reactivation for B2B teams. Pick a service or book a call.",
         body, schemas=[faq_schema(faqs)], crumbs=[("Services", "services.html")])

# ------------------------------------------------------------------
# SERVICE PAGE TEMPLATE
# ------------------------------------------------------------------
def service_page(slug, title, h1, seo_title, meta, answer, included, metrics, whofor, faqs, price=None):
    ex = SVC_EXTRA.get(slug, {})
    answer = ex.get("answer") or answer
    faqs = list(faqs) + [tuple(q) for q in ex.get("faqs_add", [])]
    extra_html = (f'<section><div class="container narrow prose">{ex["extra_html"]}</div></section>'
                  if ex.get("extra_html") else "")
    inc = "".join(f'<li>{i}</li>' for i in included)
    met = "".join(
        f'<div class="metric-row"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in metrics
    )
    who = "".join(f'<li>{w}</li>' for w in whofor)
    service_schema = {
        "@context": "https://schema.org", "@type": "Service",
        "serviceType": title, "name": f"{title} by {NAME}",
        "provider": {"@id": f"{SITE}/#org"},
        "areaServed": "Worldwide", "audience": {"@type": "BusinessAudience", "audienceType": "B2B companies"},
        "description": b.strip_tags(answer), "url": f"{SITE}/{slug}.html",
    }
    if slug == "appointment-setting":
        service_schema["offers"] = {"@type": "Offer", "priceCurrency": "USD",
            "priceSpecification": {"@type": "UnitPriceSpecification", "minPrice": 2000, "maxPrice": 6000,
                                   "priceCurrency": "USD", "unitText": "MONTH"}}
    price_html = ""
    if price:
        price_html = f'''<div class="callout" style="margin-top:26px">
          <strong style="color:var(--ink)">Typical investment:</strong> {price}
          <a href="{BOOK}" style="margin-left:8px">Get a custom quote {A}</a></div>'''
    body = f'''
<section class="hero">
<div class="container crumb"><a href="./">Home</a> / <a href="services.html">Services</a> / {title}</div>
  <div class="container hero-inner" style="padding-top:46px;padding-bottom:56px">
    <div class="narrow">
      {svc_icon_html(slug)}
      <span class="eyebrow" style="margin-top:14px">{title}</span>
      <h1>{h1}</h1>
      <p class="lede mt-1">{meta}</p>
      <div class="hero-cta mt-2"><a href="{BOOK}" class="btn btn-primary btn-lg">Book a call {A}</a>
        <a href="results.html" class="btn btn-ghost btn-lg">See results</a></div>
    </div>
  </div>
</section>

<section>
  <div class="container narrow">
    <p class="answer">{answer}</p>
  </div>
</section>

<section class="section-tight">
  <div class="container">
    <div class="split">
      <div class="txt">
        <span class="eyebrow">What's included</span>
        <h2>Done for you, end to end</h2>
        <ul class="checks mt-2">{inc}</ul>
        {price_html}
      </div>
      <div class="panel">
        <div class="cap" style="color:var(--muted);font-size:.8rem;letter-spacing:.04em;text-transform:uppercase;font-weight:700;margin-bottom:8px">At a glance</div>
        {met}
      </div>
    </div>
  </div>
</section>

{process_steps()}

<section class="bg-soft">
  <div class="container narrow">
    <span class="eyebrow">Who it's for</span>
    <h2>A great fit if…</h2>
    <ul class="checks mt-2">{who}</ul>
  </div>
</section>

{extra_html}
{faq_block(faqs)}
{related_services(slug)}
{cta_band()}
'''
    page(f"{slug}.html", seo_title, meta, body,
         schemas=[service_schema, faq_schema(faqs)],
         crumbs=[("Services", "services.html"), (title, f"{slug}.html")])

# ---- individual service content ----
def build_services_detail():
    service_page(
        "appointment-setting", "Appointment Setting",
        "Appointment setting services that book qualified B2B meetings",
        "Appointment Setting Services & Company | ClearLeads",
        "Done-for-you appointment setting. We book qualified B2B sales meetings on your calendar through cold email and LinkedIn outreach. No-shows replaced free.",
        "<strong>Appointment setting is a done-for-you service where we book qualified sales meetings directly onto your calendar.</strong> ClearLeads identifies decision-makers who fit your ICP, reaches them across email and LinkedIn, handles every reply, qualifies interest against agreed criteria, and schedules the meeting, so your closers only ever talk to real prospects.",
        ["Ideal customer profile and target-account list built to spec",
         "Multi-channel outreach across cold email and LinkedIn",
         "Human reply handling: objections, questions, and scheduling",
         "Meetings booked straight to your calendar with full context notes",
         "No-show handling and automatic reschedules",
         "CRM sync and weekly reporting on meetings booked"],
        [("Channels", "Email + LinkedIn"),
         ("Replies", "Handled by people"),
         ("No-shows", "Replaced free"),
         ("Go-live", "<em>~14 days</em>")],
        ["You have a proven offer and a sales team that can close but no time to prospect.",
         "Your average deal size justifies a per-meeting or retainer investment.",
         "You sell to a definable B2B buyer with real budget authority.",
         "You want to grow pipeline without the cost and ramp of hiring SDRs."],
        [("How much does appointment setting cost?",
          "<p>Most B2B appointment-setting engagements run on a monthly retainer between roughly $2,000 and $6,000, sometimes with a per-meeting or performance component. Pricing depends on target volume, market complexity, and how many channels you run. We give you a fixed quote and a realistic meeting forecast on your strategy call. See our full breakdown in <a href='blog/how-much-does-appointment-setting-cost.html'>How much does appointment setting cost?</a></p>"),
         ("What counts as a qualified meeting?",
          "<p>A meeting with a decision-maker who matches your agreed ICP and has expressed genuine interest in your offer. We set the criteria (title, company size, budget, timeline) with you before launch, so every booked meeting is one worth taking.</p>"),
         ("What happens if a prospect no-shows?",
          "<p>We track show-ups and follow up to reschedule. No-shows caused by factors within our control are replaced at no extra cost, so you only pay for meetings that count.</p>"),
         ("Do the meetings appear on our own calendar?",
          "<p>Yes. We book directly into your calendar (Calendly, Google, or Outlook) with full context notes on the prospect and the conversation, so your rep walks in prepared.</p>"),
         ("Is it better to outsource appointment setting or hire SDRs?",
          "<p>Outsourcing is usually faster and cheaper: a fully-loaded in-house SDR often costs $100k–$175k a year and takes about three months to ramp, while an agency is typically live in two to four weeks for a fraction of the cost. Read the full breakdown in <a href='blog/outsourced-sdr-vs-in-house.html'>Outsourced SDR vs in-house SDR</a>.</p>"),
         ("Can you integrate with our CRM?",
          "<p>We sync activity and booked meetings to HubSpot, Salesforce, Pipedrive, and most major CRMs so your pipeline stays clean and attributable.</p>")],
        price="a monthly retainer, typically $2k–$6k depending on volume and channels.")

    service_page(
        "ai-sdr", "AI Agentic SDR",
        "AI SDR services: agentic AI that books meetings, with humans in the loop",
        "AI SDR Services | Agentic AI Sales Development | ClearLeads",
        "AI agentic SDR service: AI agents research prospects, personalise outreach, and follow up 24/7, while our team reviews campaigns and books the meetings.",
        "<strong>An AI agentic SDR is a team of AI agents that does the work of a sales development rep, managed by ClearLeads.</strong> The agents research each prospect, write personalised emails and LinkedIn messages, run multi-step follow-ups, and answer replies within minutes, around the clock. Our strategists set the targeting, review the messaging, and step in on every real conversation, so you get AI speed and scale without the robotic, spammy outreach.",
        ["AI research agents that study each account and contact before writing",
         "Personalised email and LinkedIn messages written per prospect, not per template",
         "Always-on follow-ups and reply handling, answered in minutes, 24/7",
         "Human strategists who approve messaging and handle qualified conversations",
         "Deliverability guardrails: warmed domains, sending limits, and spam checks",
         "Meetings booked to your calendar, with CRM sync and weekly reporting"],
        [("Coverage", "<em>24/7</em>"),
         ("Research", "Per prospect"),
         ("Messages", "Personalised"),
         ("Human review", "Every campaign")],
        ["You want SDR-level output without hiring, training, and managing reps.",
         "You need to reach far more accounts than a human team can personalise for.",
         "Leads go cold because nobody replies fast enough, evenings and weekends included.",
         "You've tried AI outreach tools and got generic, spammy results."],
        [("What is an AI SDR?",
          "<p>An AI SDR (AI sales development representative) is software that does the prospecting work of a human SDR: researching prospects, writing outreach, sending follow-ups, and responding to replies. An agentic AI SDR goes further, planning and carrying out multi-step tasks on its own rather than just filling in templates.</p>"),
         ("Will prospects know they're talking to AI?",
          "<p>Messages are written to read naturally and are reviewed against your brand voice. Every qualified conversation is handed to a real person on our team before a meeting is booked, so prospects always deal with a human when it matters.</p>"),
         ("Is an AI SDR better than a human SDR?",
          "<p>AI is faster and more scalable: it researches thousands of prospects, personalises every message, and replies at any hour. Humans are better at judgment, nuance, and closing a conversation. That's why our service combines both: AI agents do the volume, our team handles the conversations that turn into meetings.</p>"),
         ("Does AI outreach hurt email deliverability?",
          "<p>Not when it's run with guardrails. We send from dedicated warmed domains, cap volume per inbox, check copy for spam signals, and monitor placement continuously. See our <a href='blog/cold-email-deliverability.html'>deliverability guide</a> for the full setup.</p>"),
         ("How is this different from your appointment-setting service?",
          "<p>Appointment setting is our human-led, done-for-you program. The AI agentic SDR uses AI agents for research, writing, and follow-up, which lets you cover many more accounts at a lower cost per prospect. Many clients combine the two.</p>")],
        price="a monthly retainer scoped to the number of accounts and channels, quoted on the call.")

    service_page(
        "cold-email", "Done-For-You Cold Email",
        "Done-for-you cold email agency that lands in the inbox",
        "Cold Email Agency | Done-For-You Cold Email | ClearLeads",
        "Done-for-you cold email agency: inbox setup, deliverability, copywriting, sending and reply handling that book meetings for SaaS and B2B teams. Book a call.",
        "<strong>Done-for-you cold email is a managed service covering everything from infrastructure to booked meetings.</strong> ClearLeads sets up dedicated sending domains and inboxes, warms them, writes and tests the copy, sends at scale, and handles every reply, engineered to land in the primary inbox and turn cold prospects into booked calls.",
        ["Dedicated domains and inboxes, fully warmed for deliverability",
         "SPF, DKIM, and DMARC configured correctly from day one",
         "Verified, ICP-matched prospect lists refreshed continuously",
         "Conversion-focused copy with ongoing A/B testing",
         "Sending, throttling, and inbox rotation managed for you",
         "Human reply handling that books the meeting"],
        [("Sending setup", "Dedicated domains"),
         ("Warm-up", "Included"),
         ("Copy", "Written and tested"),
         ("Deliverability", "Monitored weekly")],
        ["You want a predictable outbound channel without managing tooling.",
         "You've been burned by low deliverability or spam-foldered campaigns.",
         "You're a SaaS or B2B startup that needs pipeline fast.",
         "You have product-market fit and want to scale what's working."],
        [("How do you keep cold email out of spam?",
          "<p>We use dedicated domains separate from your main one, warm every inbox before sending, authenticate with SPF/DKIM/DMARC, keep volume-per-inbox low, and continuously monitor deliverability. Read our full method in <a href='blog/cold-email-deliverability.html'>Cold email deliverability: how we land in the inbox</a>.</p>"),
         ("Is cold email legal?",
          "<p>Yes, when done correctly. B2B cold outreach is permitted under CAN-SPAM (US) and, with a legitimate-interest basis and clear opt-out, under GDPR (EU). We include accurate sender identity and honour unsubscribe requests on every send.</p>"),
         ("Will you use my domain?",
          "<p>No. We register and warm dedicated lookalike domains so your primary domain's reputation is never put at risk. All replies still route to you and appear under your brand.</p>"),
         ("How many meetings can cold email book?",
          "<p>It varies by market and offer, but a well-run campaign sending ~3,000 quality emails a month typically produces 10–25 qualified conversations. We'll forecast realistically for your niche on the call. See <a href='blog/cold-email-reply-rate-benchmarks.html'>cold email reply rate benchmarks</a>.</p>"),
         ("Cold email or LinkedIn: which is better?",
          "<p>They work best together. Email gives reach and volume; LinkedIn adds trust and a second touch. See <a href='blog/cold-email-vs-linkedin-outreach.html'>Cold email vs LinkedIn outreach</a> for a full comparison.</p>")],
        price="a monthly retainer that includes all sending infrastructure and inbox warm-up.")

    service_page(
        "linkedin-outreach", "LinkedIn Outreach",
        "LinkedIn outreach that turns connections into sales meetings",
        "LinkedIn Outreach & Social Selling Services | ClearLeads",
        "Managed LinkedIn outreach for B2B. Targeted connection and message campaigns from your profile that book qualified meetings alongside cold email. Book a call.",
        "<strong>LinkedIn outreach is a managed social-selling service that books meetings from your LinkedIn profile.</strong> ClearLeads targets the right decision-makers, sends personalised connection requests and message sequences from your account, and handles the conversation through to a booked meeting, adding a trusted, face-to-name channel alongside your cold email.",
        ["ICP-based targeting using LinkedIn Sales Navigator",
         "Optimisation of your profile to convert visitors",
         "Personalised connection requests and multi-step message sequences",
         "Safe daily sending limits that protect your account",
         "Reply handling and qualification by real people",
         "Meetings booked to your calendar with conversation context"],
        [("Profile", "Optimised first"),
         ("Messages", "Personalised"),
         ("Daily limits", "Conservative"),
         ("Pairs with", "Cold email")],
        ["Your buyers are active and reachable on LinkedIn.",
         "You want a warmer, relationship-led channel to complement email.",
         "Your founders or reps want to build authority while booking meetings.",
         "You sell considered B2B products where trust shortens the cycle."],
        [("Is LinkedIn outreach safe for my account?",
          "<p>Yes. We stay well within LinkedIn's activity limits, use gradual ramp-up, and mimic natural human behaviour. Your account safety is never traded for volume.</p>"),
         ("Do you post content or just send messages?",
          "<p>Our core service is direct outreach and booking meetings. We can also advise on profile optimisation and light thought-leadership content to lift response rates, but messaging is where the meetings come from.</p>"),
         ("Do I need Sales Navigator?",
          "<p>It's strongly recommended for precise targeting and higher-quality lists. We'll help you set it up if you don't have it.</p>"),
         ("Can you run LinkedIn and cold email together?",
          "<p>Yes. Sequences that touch a prospect on both email and LinkedIn give them two ways to notice you and reply, and we time the touches so they reinforce each other.</p>")],
        price="a monthly retainer per active sending profile.")

    service_page(
        "lead-lists", "Lead List Building & Data",
        "Verified lead lists and B2B data built to your ICP",
        "B2B Lead List Building & Data Services | ClearLeads",
        "Verified B2B lead lists built to your ideal customer profile, with valid work emails and direct contact data. A low-risk way to start outbound. Get a quote.",
        "<strong>Lead list building is a service that delivers verified, ICP-matched prospect data ready for outreach.</strong> ClearLeads researches and compiles targeted lists of decision-makers (job title, company, verified business email, and LinkedIn), then triple-verifies every record so you launch campaigns on clean data instead of bounces.",
        ["Ideal customer profile defined with you",
         "Sourcing across premium B2B databases and manual research",
         "Verified business emails with low bounce guarantee",
         "Firmographic and role filters (industry, size, seniority, geo)",
         "Enrichment with LinkedIn URLs and key context fields",
         "Delivered as a clean CSV or synced to your CRM"],
        [("Built to", "Your ICP"),
         ("Emails", "Verified first"),
         ("Format", "CSV, Sheets, CRM"),
         ("Fields", "Agreed with you")],
        ["You want to test outbound before committing to a full program.",
         "Your team can run outreach but needs reliable data to run it on.",
         "You're entering a new segment and need a targeted list fast.",
         "You're tired of bounce rates wrecking your sender reputation."],
        [("How accurate is the data?",
          "<p>We triple-verify every email and target 97%+ accuracy with under 3% bounce. Any records that slip through verification are replaced.</p>"),
         ("What fields do I get?",
          "<p>Typically full name, job title, company, company size, industry, verified business email, LinkedIn URL, and location, plus any custom fields your campaigns need.</p>"),
         ("Is the data GDPR-compliant?",
          "<p>We source business contact data on a legitimate-interest basis and provide only professional, role-based information. You remain the controller for how it's used in outreach.</p>"),
         ("Can this lead into a full campaign?",
          "<p>Yes. Many clients start with a list, then have us run the outreach on it. It's the lowest-risk way to see how our data and process perform.</p>")],
        price="a per-list or per-verified-record fee, quoted to your criteria.")

    service_page(
        "web-scraping", "Data Extraction & Web Scraping",
        "Data extraction and web scraping services, delivered as clean data",
        "Web Scraping & Data Extraction Services | ClearLeads",
        "Custom web scrapers that turn websites, directories and marketplaces into clean, structured B2B data in CSV, Sheets, JSON or your CRM. Get a quote fast.",
        "<strong>Data extraction and web scraping is a service that collects information from websites and delivers it as clean, structured data.</strong> ClearLeads builds and runs custom scrapers for the sources you care about (business directories, marketplaces, job boards, review sites, competitor sites, and more), then cleans, de-duplicates, and checks the results so you get a ready-to-use dataset instead of a messy export. Run it once, or on a schedule that keeps your data fresh.",
        ["Scoping call to define sources, fields, and output format",
         "Custom scrapers built for each site, including dynamic JavaScript pages",
         "Cleaning, normalisation, and de-duplication of every record",
         "Optional enrichment with verified emails, LinkedIn URLs, and firmographics",
         "One-off extractions or scheduled runs (daily, weekly, monthly)",
         "Delivered as CSV, Google Sheets, JSON, API, or synced to your CRM"],
        [("Delivery", "<em>one-off or scheduled</em>"),
         ("Formats", "CSV, Sheets, JSON, CRM"),
         ("Quality checks", "every run"),
         ("Sources", "public web data")],
        ["You need data that isn't in any off-the-shelf B2B database.",
         "Your team copies and pastes from websites by hand.",
         "You want to track competitor pricing, listings, or job postings over time.",
         "You need a niche lead list built from directories, associations, or marketplaces."],
        [("What is web scraping?",
          "<p>Web scraping is the automated collection of information from web pages. A scraper visits the pages, pulls out the fields you need (names, prices, addresses, listings, and so on), and saves them as structured data such as a spreadsheet or database.</p>"),
         ("What can you extract data from?",
          "<p>Most public websites: business directories, marketplaces, e-commerce stores, job boards, review sites, event and exhibitor lists, association member pages, and public registries. If you can see it in a browser without logging in, we can usually extract it.</p>"),
         ("Is web scraping legal?",
          "<p>Collecting publicly available data is generally lawful, but it depends on the source and how the data is used. We only collect public data, don't bypass logins or paywalls, respect rate limits, and review each project's sources and terms before we start. Where personal data is involved, we handle it in line with GDPR and similar laws.</p>"),
         ("How is this different from your lead list service?",
          "<p>Our <a href='lead-lists.html'>lead list service</a> builds prospect lists from B2B databases. Data extraction goes to the original source: any website, any fields you need. It's the right choice for niche markets, non-contact data like pricing or listings, or data that needs refreshing on a schedule.</p>"),
         ("Can you keep the data updated?",
          "<p>Yes. We can run your scrapers on a schedule and deliver fresh data daily, weekly, or monthly, flagging what changed since the last run.</p>")],
        price="a per-project fee for one-off extractions, or a monthly fee for scheduled runs, quoted to your sources and volume.")

    service_page(
        "database-reactivation", "Database Reactivation",
        "Database reactivation that revives cold and dormant leads",
        "Database Reactivation: Revive Old B2B Leads | ClearLeads",
        "Revive old, cold and dormant leads with fresh sequences, turning a list you already own into booked meetings and new pipeline. Book a free strategy call.",
        "<strong>Database reactivation is a service that turns your dormant leads into new sales meetings.</strong> ClearLeads takes the old, cold, and unconverted contacts already in your CRM, cleans and re-verifies them, and runs fresh, relevant multi-channel sequences to re-engage buyers whose timing may finally be right. That's pipeline from a list you've already paid for.",
        ["Audit and cleansing of your existing database",
         "Re-verification of stale email and contact data",
         "Segmentation by past intent, source, and recency",
         "New messaging angles that give a reason to re-engage",
         "Multi-channel re-engagement across email and LinkedIn",
         "Booked meetings and a re-scored, usable list"],
        [("Starts from", "Your CRM"),
         ("Contacts", "Re-verified first"),
         ("Messaging", "Fresh and relevant"),
         ("Replies", "Handled by people")],
        ["You have thousands of old leads or trial users gathering dust.",
         "You've changed your offer, pricing, or ICP since you captured them.",
         "You want quick pipeline without paying for brand-new data.",
         "Your CRM is full of contacts nobody has touched in 6+ months."],
        [("Why reactivate instead of buying new leads?",
          "<p>Contacts already in your database know your brand and once showed interest, so they convert cheaper and faster than cold-sourced leads. Reactivation typically costs around 60% less per meeting.</p>"),
         ("Won't these leads be annoyed to hear from us?",
          "<p>Not when the message is relevant. We lead with a genuine reason to reconnect (a new capability, a changed price, a relevant result) and always honour opt-outs.</p>"),
         ("What if the data is really old?",
          "<p>We re-verify and cleanse first, dropping dead records and updating what we can, so you're only messaging reachable, valid contacts.</p>"),
         ("How fast does reactivation work?",
          "<p>Because there's no list-building lag, campaigns can launch within days and produce meetings in the first two to three weeks.</p>")],
        price="a fixed project fee based on database size, or a monthly retainer.")

    service_page(
        "outbound-system-setup", "Outbound System Setup",
        "Outbound system setup: your outreach machine, built once",
        "Outbound System Setup: Outreach Infrastructure | ClearLeads",
        "A one-time outbound build: sending infrastructure, tooling, ICP, sequences and playbooks, set up so your team can run outreach in-house. See what's included.",
        "<strong>Outbound system setup is a one-time build of the complete infrastructure your team needs to run outreach in-house.</strong> ClearLeads configures your domains, inboxes, tools, CRM, ICP, sequences, and reporting, then hands you a documented, ready-to-run outbound engine. Ideal if you want to own the channel rather than outsource it.",
        ["Sending infrastructure: domains, inboxes, warm-up, authentication",
         "Tool stack selection and configuration",
         "ICP definition and target-account framework",
         "Battle-tested email and LinkedIn sequence templates",
         "CRM setup, pipeline stages, and reporting dashboards",
         "Playbooks and a training session for your team"],
        [("Setup time", "<em>2–3 wks</em>"),
         ("Handover", "docs + training"),
         ("Ready to send", "day one"),
         ("Ongoing fees", "none")],
        ["You want to build outbound in-house but skip the trial-and-error.",
         "You have (or are hiring) SDRs who need a system to run.",
         "You'd rather own the channel long-term than outsource it.",
         "You need it set up correctly once, without deliverability landmines."],
        [("What's the difference from your managed service?",
          "<p>Managed service means we run outbound for you every month. System setup is a one-time build: we construct and document everything, then hand it to your team to operate. No ongoing retainer.</p>"),
         ("Can you train our SDRs?",
          "<p>Yes. Handover includes written playbooks plus a live training session so your reps can run and optimise the system confidently.</p>"),
         ("What if we want help later?",
          "<p>Many setup clients bring us back for a managed program or a periodic optimisation review. There's no obligation either way.</p>"),
         ("How long until we're sending?",
          "<p>The full build takes about two to three weeks, mostly driven by inbox warm-up. After handover your team can send from day one.</p>")],
        price="a one-time project fee, scoped on the call.")

# ------------------------------------------------------------------
# HOW IT WORKS
# ------------------------------------------------------------------
def build_how():
    faqs = [
        ("How long until the system is live?",
         "<p>About 14 days. The main dependency is inbox warm-up, which can't be rushed without hurting deliverability. Strategy, lists, and copy are built in parallel during that window.</p>"),
        ("What do you need from us to start?",
         "<p>An intro call to define your ICP and offer, access or details for calendar and CRM, and a quick approval of the messaging. From there we run the machine.</p>"),
        ("How involved do we need to be?",
         "<p>Lightly. You approve strategy and messaging up front and take the meetings we book. We handle prospecting, sending, and reply management day to day, and report weekly.</p>"),
        ("How do you report progress?",
         "<p>You get a live dashboard plus a weekly numbers call covering sends, reply rates, and meetings booked, with next-step optimisations.</p>"),
    ]
    steps_full = [
        ("Discovery & ICP", "We run a kickoff to define your ideal customer profile, sharpen your positioning, and agree exactly what a 'qualified meeting' means for you. This is where good outbound is won or lost.",
         ["Ideal customer profile & target accounts", "Offer and messaging positioning", "Qualification criteria agreed", "Meeting forecast set"]),
        ("Build & infrastructure", "We stand up dedicated sending infrastructure, warm the inboxes, build your verified prospect list, and write channel-specific copy. Everything is engineered for the primary inbox.",
         ["Dedicated domains & inboxes warmed", "SPF/DKIM/DMARC authenticated", "Verified ICP prospect list", "Email & LinkedIn copy written and tested"]),
        ("Launch & book", "Sequences go live across email and LinkedIn. Our team handles every reply (questions, objections, scheduling) and books qualified meetings straight to your calendar with full context.",
         ["Multi-channel sequences live", "Human reply handling & qualification", "Meetings booked to your calendar", "Context notes for every meeting"]),
        ("Optimise & scale", "We report weekly on real numbers, A/B test copy and lists, retire what underperforms, and scale what converts, so cost per meeting drops and pipeline compounds month over month.",
         ["Weekly reporting & numbers call", "A/B testing of copy and lists", "Continuous deliverability monitoring", "Scale winning segments"]),
    ]
    blocks = ""
    for i, (t, d, pts) in enumerate(steps_full, 1):
        rev = " rev" if i % 2 == 0 else ""
        checks = "".join(f'<li>{p}</li>' for p in pts)
        blocks += f'''<section class="{'bg-soft' if i%2 else ''}">
  <div class="container">
    <div class="split{rev}">
      <div class="txt">
        <div class="step" style="display:inline-block"><div class="n">{i}</div></div>
        <h2>{t}</h2><p class="lede" style="font-size:1.08rem">{d}</p>
      </div>
      <div class="panel"><ul class="checks">{checks}</ul></div>
    </div>
  </div>
</section>'''
    body = f'''
<section class="hero">
<div class="container crumb"><a href="./">Home</a> / How It Works</div>
  <div class="container hero-inner" style="padding-top:48px">
    <div class="narrow">
      <span class="eyebrow">How it works</span>
      <h1>How ClearLeads books qualified meetings for you</h1>
      <p class="lede mt-1">A transparent, four-stage system. You approve the strategy and take the meetings; we build the engine, run the outreach, and prove it with weekly numbers.</p>
      <div class="hero-cta mt-2"><a href="{BOOK}" class="btn btn-primary btn-lg">Book a call {A}</a></div>
    </div>
  </div>
</section>
<section class="section-tight">
  <div class="container narrow">
    <p class="answer"><strong>ClearLeads books meetings in four stages: discovery, build, launch, and optimise.</strong> We define your ICP and offer, stand up warmed sending infrastructure with verified lists and copy, launch multi-channel outreach with human reply handling, and then report and optimise weekly, typically going live within 14 days.</p>
  </div>
</section>
{blocks}
{stat_band()}
{faq_block(faqs)}
{cta_band()}
'''
    page("how-it-works.html",
         "How It Works | ClearLeads Appointment Setting Process",
         "See how ClearLeads books qualified B2B meetings: discovery and ICP, infrastructure build, multi-channel launch, and weekly optimisation. Live in about 14 days.",
         body, schemas=[faq_schema(faqs)], crumbs=[("How It Works", "how-it-works.html")])

# ------------------------------------------------------------------
# RESULTS
# ------------------------------------------------------------------
def build_results():
    report = [
        ("target", "Qualified meetings", "Booked and held meetings with decision-makers who match the criteria we agree with you before launch. This is the number we're measured on."),
        ("mail", "Replies, not opens", "Total and positive replies, with real examples. We treat open rates with caution, since privacy features make them unreliable."),
        ("shield", "Deliverability health", "Inbox placement, bounce and spam signals, checked weekly, with volume pulled back the moment anything dips."),
        ("chart", "What we're testing", "Which lists, angles and messages are running, what won last week, and what changes next."),
    ]
    cells = "".join(f'<div class="card"><div class="ico">{ICONS[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in report)
    week = [("Prospects contacted", "By channel"), ("Replies / positive replies", "With examples"),
            ("Meetings booked", "With context notes"), ("Meetings held", "No-shows rebooked"),
            ("Deliverability", "Healthy / action taken"), ("Next week", "Tests and changes")]
    rows = "".join(f'<div class="metric-row"><span class="k">{k}</span><span class="v sm">{v}</span></div>' for k, v in week)
    body = f'''
<section class="hero">
<div class="container crumb"><a href="./">Home</a> / Results</div>
  <div class="container hero-inner" style="padding-top:48px">
    <div class="narrow">
      <span class="eyebrow">Results &amp; reporting</span>
      <h1>How we measure results, and how you'll see them</h1>
      <p class="lede mt-1">We're measured on one thing: qualified meetings booked. Here's exactly what we count, what we report every week, and how we set a forecast you can hold us to.</p>
      <div class="hero-cta mt-2"><a href="{BOOK}" class="btn btn-primary btn-lg">Get your forecast {A}</a></div>
    </div>
  </div>
</section>
<section>
  <div class="container narrow">
    <p class="answer"><strong>ClearLeads measures results in qualified meetings booked and held.</strong> Before launch we agree what "qualified" means for you (title, company size, industry, intent). Every week you get a written report and a call covering prospects contacted, replies, meetings booked and held, deliverability health, and what we're testing next.</p>
  </div>
</section>
<section class="section-tight">
  <div class="container">
    <div class="section-head"><span class="eyebrow">What we count</span><h2>Four numbers we report on, every week</h2></div>
    <div class="grid grid-4">{cells}</div>
  </div>
</section>
<section class="bg-soft">
  <div class="container">
    <div class="split">
      <div class="txt">
        <span class="eyebrow">Weekly report</span>
        <h2>The same report, every Monday</h2>
        <p>A short written summary plus a call with your strategist. No dashboards full of vanity metrics: just what happened, what it means, and what we're doing next.</p>
        <ul class="checks mt-2"><li>Shared with everyone on your team you choose</li><li>Every booked meeting listed with context notes</li><li>Raw replies available on request</li></ul>
      </div>
      <div class="panel"><div class="cap rep-cap">Sample report layout</div>{rows}</div>
    </div>
  </div>
</section>
<section class="bg-navy">
  <div class="container narrow center">
    <span class="eyebrow on-dark">A note on numbers</span>
    <h2>We forecast honestly and report weekly</h2>
    <p>Outbound results vary by market, offer, and deal size. We won't promise a number we can't defend. Instead, we give you a realistic forecast up front and show the actual sends, replies, and meetings every single week.</p>
    <a href="{BOOK}" class="btn btn-primary btn-lg mt-1">Get your forecast {A}</a>
  </div>
</section>
{testimonial_row()}
{cta_band()}
'''
    page("results.html",
         "Results & Reporting | How ClearLeads Measures Outbound",
         "How ClearLeads measures lead generation: qualified meetings booked and held, replies, deliverability health, plus a weekly report and call. See a sample report.",
         body, crumbs=[("Results", "results.html")])

# ------------------------------------------------------------------
# ABOUT
# ------------------------------------------------------------------
def build_about():
    values = [
        ("target", "Meetings over metrics", "We're paid to book qualified meetings, not to inflate open rates. Every decision ladders up to pipeline."),
        ("shield", "Radical transparency", "Real numbers, every week. If something isn't working we tell you, then we fix it."),
        ("bolt", "Speed with craft", "Live in about 14 days, but never at the expense of deliverability or message quality."),
    ]
    vcells = "".join(f'<div class="card"><div class="ico">{ICONS[i]}</div><h3>{t}</h3><p>{d}</p></div>' for i, t, d in values)
    faqs = [
        ("Where is ClearLeads based?",
         "<p>We're a distributed B2B lead generation team serving clients across North America, Europe, and Asia, with operational roots in India. Outbound is run in your prospects' time zones.</p>"),
        ("Who will run my campaigns?",
         "<p>A dedicated strategist plus reply-handling specialists, not an anonymous queue. You'll know your team and speak with them on the weekly call.</p>"),
        ("Why the name ClearLeads?",
         "<p>Because outbound is usually a black box. We built the opposite: clear targeting, clear messaging, and clear reporting on the only metric that matters: booked meetings.</p>"),
    ]
    body = f'''
<section class="hero">
<div class="container crumb"><a href="./">Home</a> / About</div>
  <div class="container hero-inner" style="padding-top:48px">
    <div class="narrow">
      <span class="eyebrow">About ClearLeads</span>
      <h1>We build pipeline for B2B teams that would rather be closing</h1>
      <p class="lede mt-1">ClearLeads exists because most companies know outbound works but don't have the time, tooling, or patience to run it well. So we run it for them, and we report every number along the way.</p>
      <div class="hero-cta mt-2"><a href="{BOOK}" class="btn btn-primary btn-lg">Book a call {A}</a></div>
    </div>
  </div>
</section>
<section>
  <div class="container narrow">
    <p class="answer"><strong>ClearLeads is an agentic lead generation and data services company.</strong> We help B2B companies book qualified sales meetings and get the data they need, combining AI agents, human strategists, done-for-you cold email and LinkedIn campaigns, verified lead lists, and custom data extraction, with honest weekly reporting so clients get pipeline and data they can trust.</p>
    <h2 class="mt-3">Our story</h2>
    <p>ClearLeads started with a simple frustration: talented sales teams stuck doing their own prospecting, and outbound "experts" hiding behind vanity metrics. We'd seen how much pipeline a well-built outbound system could produce, and how rarely it was actually built well.</p>
    <p>So we assembled a team obsessed with two things: landing in the primary inbox, and booking meetings worth taking. No black boxes, no meaningless dashboards. Just clear targeting, clear messaging, and a weekly call where we show you exactly what happened and what's next.</p>
    <p>Today we run outbound for B2B SaaS, consultancies, agencies, and service businesses across the globe, and we're still measured on the same single number: qualified meetings booked.</p>
  </div>
</section>
<section class="bg-soft">
  <div class="container">
    <div class="section-head"><span class="eyebrow">What we believe</span><h2>Three principles behind every campaign</h2></div>
    <div class="grid grid-3">{vcells}</div>
  </div>
</section>
{stat_band()}
{faq_block(faqs)}
{cta_band()}
'''
    page("about.html",
         "About ClearLeads | B2B Lead Generation & Outbound Agency",
         "ClearLeads is a B2B lead generation and appointment-setting agency: verified data, AI research agents, people who handle replies, honest weekly reporting.",
         body, schemas=[faq_schema(faqs)], crumbs=[("About", "about.html")])

# ------------------------------------------------------------------
# CONTACT / BOOK
# ------------------------------------------------------------------
def build_contact():
    faqs = [
        ("What happens on the call?",
         "<p>A focused 30 minutes: we learn your offer and ICP, tell you honestly whether outbound is a fit, outline the plan, and give you a realistic meeting forecast and quote. No pressure and no obligation.</p>"),
        ("How much does it cost to work with ClearLeads?",
         "<p>Most managed programs run on a monthly retainer between roughly $2,000 and $6,000 depending on volume and channels; lead lists and one-time builds are quoted separately. You'll get a fixed quote on the call.</p>"),
        ("How soon can we start?",
         "<p>Onboarding usually begins within a few days of the call, and campaigns go live in about 14 days once inboxes are warmed.</p>"),
    ]
    body = f'''
<section class="hero hero-dark">
<div class="container crumb"><a href="./">Home</a> / Book a call</div>
  <div class="container hero-inner" style="padding-top:56px;padding-bottom:56px">
    <div class="narrow">
      <span class="eyebrow on-dark">Book a call</span>
      <h1>Let's fill your calendar with qualified meetings</h1>
      <p class="hero-sub">Grab a 30-minute strategy call. We'll map your ICP, tell you honestly whether outbound fits, and give you a realistic forecast and quote. No pressure, no long contracts.</p>
    </div>
  </div>
</section>
<section>
  <div class="container">
    <p class="answer" style="max-width:760px;margin:0 auto 40px"><strong>Booking a call with ClearLeads takes about 30 minutes.</strong> We'll discuss your ideal customer, your offer, and your goals, then show you the plan and a realistic meeting forecast. You'll leave the call knowing exactly what outbound could produce for you and what it would cost, whether or not you work with us.</p>
    <div class="book-grid">
      <div>
        <h2>Pick a time</h2>
        <p class="lede" style="font-size:1.05rem">Choose a slot that suits you and we'll send a calendar invite with a short intake form.</p>
        <div class="booking-embed" id="book">
          <iframe src="{BOOKING_EMBED}" title="Book a call with ClearLeads"
                  width="100%" height="660" frameborder="0" loading="lazy"
                  style="border:0;display:block;min-height:660px"></iframe>
        </div>
        <p class="center" style="margin-top:14px;font-size:.92rem;color:var(--muted)">Calendar not loading?
          <a href="{BOOKING_SHORT}" target="_blank" rel="noopener">Open the scheduler in a new tab {A}</a></p>
      </div>
      <div>
        <h2>Prefer to send a note?</h2>
        <p class="lede" style="font-size:1.05rem">Tell us a little about your goals and we'll reply within one business day.</p>
        <form class="lead mt-2" id="lead-form" action="https://api.web3forms.com/submit" method="POST">
          <input type="hidden" name="access_key" value="{FORM_KEY}">
          <input type="hidden" name="subject" value="New ClearLeads enquiry">
          <input type="hidden" name="from_name" value="clearleads.co contact form">
          <input type="hidden" name="redirect" value="{SITE}/contact.html?sent=1">
          <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true" style="display:none">
          <div><label for="name">Name</label><input id="name" name="name" required placeholder="Jane Doe"></div>
          <div><label for="email">Work email</label><input id="email" type="email" name="email" required placeholder="jane@company.com"></div>
          <div><label for="company">Company</label><input id="company" name="company" placeholder="Company Inc."></div>
          <div><label for="service">What are you interested in?</label>
            <select id="service" name="service">
              <option>Appointment Setting</option>
              <option>AI Agentic SDR</option>
              <option>Done-For-You Cold Email</option>
              <option>LinkedIn Outreach</option>
              <option>Lead List Building &amp; Data</option>
              <option>Data Extraction &amp; Web Scraping</option>
              <option>Database Reactivation</option>
              <option>Outbound System Setup</option>
              <option>Not sure yet</option>
            </select></div>
          <div><label for="msg">Anything we should know?</label><textarea id="msg" name="message" rows="4" placeholder="Our ICP is… our goal is…"></textarea></div>
          <button class="btn btn-primary btn-lg" type="submit">Request a call {A}</button>
          <p class="form-error" role="alert" hidden style="color:#B42318;margin:0">Something went wrong sending your message. Please email <a href="mailto:{b.EMAIL}">{b.EMAIL}</a> instead.</p>
        </form>
        <script>
        // Web3Forms emails each enquiry to {b.EMAIL}. With no access key configured,
        // fall back to opening a pre-filled email so a lead is never silently dropped.
        (function(){{
          var f = document.getElementById('lead-form'), key = {json.dumps(FORM_KEY)};
          var thanks = '<div class="callout"><strong>Thanks! We\\'ll be in touch within one business day.</strong></div>';
          if (location.search.indexOf('sent=1') > -1) {{ f.innerHTML = thanks; return; }}
          f.addEventListener('submit', function(e){{
            e.preventDefault();
            var btn = f.querySelector('button[type=submit]'), err = f.querySelector('.form-error');
            var v = function(n){{ return f.elements[n].value; }};
            if (!key) {{
              var body = 'Name: ' + v('name') + '\\nEmail: ' + v('email') + '\\nCompany: ' + v('company') +
                         '\\nInterested in: ' + v('service') + '\\n\\n' + v('message');
              location.href = 'mailto:{b.EMAIL}?subject=' + encodeURIComponent('New ClearLeads enquiry') +
                              '&body=' + encodeURIComponent(body);
              return;
            }}
            btn.disabled = true; err.hidden = true;
            fetch('https://api.web3forms.com/submit', {{
              method: 'POST', headers: {{'Accept': 'application/json'}}, body: new FormData(f)
            }}).then(function(r){{ return r.json().then(function(d){{ if (!r.ok || !d.success) throw d; }}); }})
              .then(function(){{ f.innerHTML = thanks; }})
              .catch(function(){{ btn.disabled = false; err.hidden = false; }});
          }});
        }})();
        </script>
      </div>
    </div>
  </div>
</section>
<section class="bg-soft">
  <div class="container center">
    <div class="grid grid-3" style="max-width:820px;margin:0 auto">
      <div><div class="stat"><div class="num" style="font-size:1.4rem">30 min</div><div class="lbl">Strategy call, no pressure</div></div></div>
      <div><div class="stat"><div class="num" style="font-size:1.4rem">Mon–Fri</div><div class="lbl">We reply within 1 business day</div></div></div>
      <div><div class="stat"><div class="num" style="font-size:1.4rem">clearleads.co</div><div class="lbl">B2B Lead Generation</div></div></div>
    </div>
  </div>
</section>
<section>
  <div class="container narrow">
    <span class="eyebrow">Business details</span>
    <h2>Contact ClearLeads</h2>
    <div class="biz-card mt-2">
      <div><span class="k">Email</span><a href="mailto:{b.biz("contact_email")}">{b.biz("contact_email")}</a></div>
      <div><span class="k">Business</span>{b.biz("legal_name")}, a sole proprietorship of {b.biz("proprietor")}</div>
      <div><span class="k">GSTIN</span>{b.biz("gstin")}</div>
      <div><span class="k">Address</span>{b.biz("address")}</div>
    </div>
  </div>
</section>
{faq_block(faqs)}
'''
    page("contact.html",
         "Book a Strategy Call | ClearLeads B2B Lead Generation",
         "Book a free 30-minute strategy call with ClearLeads. We map your ICP, forecast qualified meetings and give you a fixed quote. No pressure, no long contracts.",
         body, schemas=[faq_schema(faqs)], crumbs=[("Book a call", "contact.html")])

# ------------------------------------------------------------------
# BLOG INDEX + ARTICLES
# ------------------------------------------------------------------
# (slug, title, excerpt, tag, published, modified); newest first on the blog index
ARTICLES = [
    ("outsourced-sdr-vs-in-house", "Outsourced SDR vs in-house SDR: cost, ramp time, and results",
     "The fully-loaded cost of an in-house SDR versus an outsourced SDR agency, side by side, and how to decide.", "Strategy",
     "2026-11-03", "2026-12-17"),
    ("how-to-choose-a-lead-generation-agency", "How to choose a B2B lead generation agency: 12 questions to ask",
     "A buyer's checklist for vetting lead generation and appointment-setting agencies before you sign.", "Buying guide",
     "2026-11-03", "2026-12-17"),
    ("what-is-appointment-setting", "What is B2B appointment setting? A complete guide",
     "What appointment setters do, how the process works, what it costs, and when it beats hiring SDRs.", "Fundamentals",
     "2026-11-03", "2026-12-17"),
    ("cold-email-reply-rate-benchmarks", "What is a good cold email reply rate? 2026 benchmarks",
     "Realistic B2B cold email open, reply, and meeting rates, and the levers that move each one.", "Benchmarks",
     "2026-11-03", "2026-12-17"),
    ("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?",
     "A clear breakdown of appointment-setting pricing models, real price ranges, and how to work out your cost per meeting.", "Pricing",
     "2026-01-15", "2026-12-17"),
    ("cold-email-vs-linkedin-outreach", "Cold email vs LinkedIn outreach: which books more meetings?",
     "How the two biggest outbound channels compare on reach, reply rates, cost, and when to use each (or both).", "Strategy",
     "2026-01-15", "2026-12-17"),
    ("cold-email-deliverability", "Cold email deliverability: how we land in the inbox",
     "The exact setup (domains, warm-up, authentication, and sending discipline) that keeps cold email out of spam.", "Deliverability",
     "2026-01-15", "2026-12-17"),
]
ARTICLE_DATES = {a[0]: (a[4], a[5]) for a in ARTICLES}

def human_date(iso):
    import datetime
    return datetime.date.fromisoformat(iso).strftime("%B %Y")

def build_blog_index():
    cards = ""
    for slug, title, excerpt, tag, *_ in ARTICLES:
        cards += f'''<a class="card" href="{slug}.html" style="text-decoration:none">
          <div class="tag-row"><span class="tag">{tag}</span></div>
          <h3>{title}</h3><p>{excerpt}</p><span class="learn">Read article {A}</span></a>'''
    body = f'''
<section class="hero">
<div class="container crumb"><a href="../">Home</a> / Blog</div>
  <div class="container hero-inner" style="padding-top:48px">
    <div class="narrow">
      <span class="eyebrow">Resources</span>
      <h1>Outbound & lead generation, explained</h1>
      <p class="lede mt-1">Practical guides on appointment setting, cold email, LinkedIn outreach, and building B2B pipeline, written to actually answer the question, not pad it out.</p>
    </div>
  </div>
</section>
<section class="section-tight">
  <div class="container"><div class="grid grid-3">{cards}</div></div>
</section>
{cta_band(prefix="../")}
'''
    blog_schema = {
        "@context": "https://schema.org", "@type": "Blog", "name": f"{NAME} Blog",
        "url": f"{SITE}/blog/", "publisher": {"@id": f"{SITE}/#org"},
        "blogPost": [{"@type": "BlogPosting", "headline": t, "url": f"{SITE}/blog/{s}.html",
                      "datePublished": pub, "dateModified": mod}
                     for s, t, _, _, pub, mod in ARTICLES],
    }
    page("blog/index.html",
         "Blog | B2B Lead Generation & Outbound Guides | ClearLeads",
         "Practical, sourced guides on appointment setting, cold email, LinkedIn outreach, pricing and B2B pipeline. Learn how outbound really works from ClearLeads.",
         body, schemas=[blog_schema], prefix="../", canonical=f"{SITE}/blog/",
         crumbs=[("Blog", "blog/")])

def article(slug, seo_title, meta, h1, tag, read, dek, answer, sections_html, faqs, related=None):
    published, modified = ARTICLE_DATES[slug]
    more = _extra(f"blog_{slug}.html")
    if more:
        sections_html = sections_html + more
        faqs = list(faqs) + [tuple(q) for q in json.loads(_extra(f"blog_{slug}.faq.json") or "[]")]
        words = len(b.strip_tags(answer + sections_html).split())
        read = max(int(read), round(words / 230))
    art_schema = {
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": h1, "description": meta, "image": b.OG_IMAGE,
        "author": {"@type": "Organization", "name": f"{NAME} team", "url": f"{SITE}/about.html"},
        "publisher": {"@id": f"{SITE}/#org"},
        "mainEntityOfPage": f"{SITE}/blog/{slug}.html", "datePublished": published,
        "dateModified": modified, "articleSection": tag, "inLanguage": "en",
    }
    rel = related or []
    rel_cards = ""
    for rslug, rtitle in rel:
        rel_cards += f'<a class="card" href="{rslug}.html" style="text-decoration:none"><h3>{rtitle}</h3><span class="learn">Read {A}</span></a>'
    rel_html = f'''<section class="bg-soft"><div class="container">
      <div class="section-head"><span class="eyebrow">Keep reading</span><h2>Related guides</h2></div>
      <div class="grid grid-2" style="max-width:820px;margin:0 auto">{rel_cards}</div></div></section>''' if rel else ""
    faq_html = faq_block(faqs) if faqs else ""
    body = f'''
<article>
<section class="article-head">
<div class="container crumb"><a href="../">Home</a> / <a href="./">Blog</a> / {h1}</div>
  <div class="container article">
    <div class="tag-row"><span class="tag">{tag}</span></div>
    <h1>{h1}</h1>
    <p class="meta">By the ClearLeads team · Updated <time datetime="{modified}">{human_date(modified)}</time> · {read} min read</p>
    <p class="lede">{dek}</p>
  </div>
</section>
<section style="padding-top:0">
  <div class="container article">
    <p class="answer">{answer}</p>
    {sections_html}
    <div class="callout mt-3">
      <strong style="color:var(--ink)">Want the short version for your business?</strong>
      <p class="mb-0 mt-1">Book a 30-minute call and we'll give you a realistic forecast and a fixed quote. <a href="../{BOOK}">Book a call →</a></p>
    </div>
  </div>
</section>
</article>
{faq_html}
{rel_html}
{cta_band(prefix="../")}
'''
    page(f"blog/{slug}.html", seo_title, meta, body,
         schemas=[art_schema] + ([faq_schema(faqs)] if faqs else []),
         prefix="../", crumbs=[("Blog", "blog/"), (h1, f"blog/{slug}.html")],
         og_type="article", published=published, modified=modified)

def build_articles():
    # 1) Appointment setting cost
    sections = '''
<h2>The three ways appointment setting is priced</h2>
<p>Almost every agency uses one of three pricing models. Knowing which you're being quoted matters more than the headline number.</p>
<table>
<tr><th>Model</th><th>Typical range</th><th>Best when</th></tr>
<tr><td>Monthly retainer</td><td>$2,000–$6,000 / mo</td><td>You want predictable volume and full-funnel ownership</td></tr>
<tr><td>Pay-per-meeting</td><td>$100–$750+ / meeting</td><td>You want to pay purely for output (watch qualification rules)</td></tr>
<tr><td>Hybrid (base + per-meeting)</td><td>$1,500 base + $75–$150 / meeting</td><td>You want aligned incentives and some cost predictability</td></tr>
</table>
<p>A pure retainer aligns the agency with building a durable system; pay-per-meeting shifts risk to the agency but can incentivise loosely-qualified bookings unless the criteria are airtight. Hybrids try to get the best of both.</p>
<h2>What actually drives the price</h2>
<ul>
<li><strong>Target volume.</strong> More meetings means more sending infrastructure, data, and reply handling.</li>
<li><strong>Market difficulty.</strong> Reaching CFOs at enterprises costs more per meeting than reaching founders at startups.</li>
<li><strong>Channels.</strong> Email-only is cheaper than a multi-channel email + LinkedIn program.</li>
<li><strong>Data.</strong> Niche or hard-to-source ICPs raise list-building cost.</li>
</ul>
<h2>How to calculate your real cost per meeting</h2>
<p>Divide the total monthly cost by qualified meetings booked. A $4,000 retainer that produces 20 qualified meetings is $200 per meeting. Then compare that to what a meeting is worth: if your average deal is $15,000 and you close 1 in 5 meetings, each meeting is worth $3,000 in expected revenue, making $200 an easy trade.</p>
<div class="callout"><strong style="color:var(--ink)">Rule of thumb:</strong> if your cost per qualified meeting is under 10% of your average deal value, outbound is almost always worth scaling.</div>
<h2>Watch-outs when comparing quotes</h2>
<ul>
<li>Is inbox infrastructure and warm-up <em>included</em>, or billed separately?</li>
<li>How is a "qualified meeting" defined, and who replaces no-shows?</li>
<li>Is there a long lock-in, or month-to-month after ramp?</li>
<li>Are you paying for leads, or for booked meetings? They're not the same.</li>
</ul>
'''
    faqs = [
        ("How much does appointment setting cost per month?",
         "<p>Most B2B appointment-setting retainers run between $2,000 and $6,000 per month, depending on meeting volume, market difficulty, and how many channels you use. Pay-per-meeting deals typically range from about $100 to $750 or more per qualified meeting.</p>"),
        ("Is pay-per-meeting cheaper than a retainer?",
         "<p>Not necessarily. Pay-per-meeting shifts risk to the agency but can cost more per booking and can incentivise loose qualification. A retainer usually produces a lower cost per meeting once the system matures, provided volume is there.</p>"),
        ("What's a good cost per qualified meeting?",
         "<p>If your cost per qualified meeting is under about 10% of your average deal value, the economics work well. For a $15,000 average deal, anything under roughly $1,500 per meeting is healthy, and most programs come in far below that.</p>"),
    ]
    article("how-much-does-appointment-setting-cost",
            "How Much Does Appointment Setting Cost in 2026? Prices",
            "Appointment setting costs $2,000 to $6,000 a month on retainer or $100 to $750+ per meeting. See pricing models, cost drivers and your cost per meeting.",
            "How much does appointment setting cost in 2026?",
            "Pricing", 6,
            "Pricing models, real ranges, and how to work out whether the numbers make sense for your business.",
            "<strong>Appointment setting typically costs $2,000–$6,000 per month on a retainer, or roughly $100–$750+ per qualified meeting on a pay-per-meeting model.</strong> The right number depends on your target volume, how hard your market is to reach, and how many channels you run. The metric that matters most is cost per qualified meeting measured against your average deal value.",
            sections, faqs,
            related=[("cold-email-vs-linkedin-outreach", "Cold email vs LinkedIn outreach: which books more meetings?"),
                     ("cold-email-deliverability", "Cold email deliverability: how we land in the inbox")])

    # 2) Cold email vs LinkedIn
    sections2 = '''
<h2>Reach and volume</h2>
<p>Cold email wins on raw scale. A well-run program can contact thousands of prospects a month across multiple inboxes. LinkedIn is capped by platform limits (LinkedIn restricts accounts that send too many invitations, so a safe pace is a modest number each week), so its ceiling is lower but its touches are warmer.</p>
<h2>Reply rates and trust</h2>
<p>LinkedIn messages usually see higher reply rates (recent studies put them around 7–10%) because there's a face, a profile, and social proof attached. Cold email reply rates are lower per message (around 3–4% total replies on average) but the far larger volume often produces more total conversations.</p>
<table>
<tr><th>Factor</th><th>Cold email</th><th>LinkedIn outreach</th></tr>
<tr><td>Monthly reach</td><td>Very high (1,000s)</td><td>Limited (100s)</td></tr>
<tr><td>Reply rate</td><td>~3–4% (all replies)</td><td>~7–10%</td></tr>
<tr><td>Trust / warmth</td><td>Lower</td><td>Higher</td></tr>
<tr><td>Cost to scale</td><td>Low per contact</td><td>Higher per contact</td></tr>
<tr><td>Setup complexity</td><td>Higher (deliverability)</td><td>Lower</td></tr>
</table>
<h2>Cost per meeting</h2>
<p>Because email scales cheaply, its cost per meeting is usually lower at volume. LinkedIn costs more per touch but can convert considered, high-value buyers who would ignore a cold email, so on big deals its cost per meeting can be very competitive.</p>
<h2>The real answer: use both</h2>
<p>The framing "email vs LinkedIn" is a trap. The best-performing outbound sequences touch a prospect on both channels: an email lands, a LinkedIn connection reinforces it, a follow-up references the earlier touch. Running both gives each buyer more than one way to notice you, and different buyers respond to different first touches.</p>
<div class="callout"><strong style="color:var(--ink)">Bottom line:</strong> lead with email for reach, layer LinkedIn for trust, and sequence them together. That combination beats any single channel.</div>
'''
    faqs2 = [
        ("Which books more meetings, cold email or LinkedIn?",
         "<p>At volume, cold email usually books more total meetings because it reaches far more prospects. LinkedIn books fewer but often higher-trust meetings. Running both in a coordinated sequence beats either channel alone.</p>"),
        ("Is LinkedIn outreach better for high-value deals?",
         "<p>Often yes. For considered, high-ticket B2B purchases, the trust and personalisation of LinkedIn can convert buyers who would ignore a cold email, making its cost per meeting competitive despite lower volume.</p>"),
        ("Can you run cold email and LinkedIn at the same time?",
         "<p>Yes, and you should. Coordinated multi-channel sequences (an email plus a LinkedIn touch that reference each other) reliably outperform single-channel outreach.</p>"),
    ]
    article("cold-email-vs-linkedin-outreach",
            "Cold Email vs LinkedIn: Which Books More Meetings?",
            "Cold email offers scale and lower cost per meeting; LinkedIn offers higher reply rates and trust. Compare both channels and learn why a combined sequence wins.",
            "Cold email vs LinkedIn outreach: which books more meetings?",
            "Strategy", 5,
            "How the two biggest outbound channels compare, and why the smartest teams stop choosing between them.",
            "<strong>Cold email books more meetings at scale thanks to far greater reach, while LinkedIn outreach earns higher reply rates and trust per message.</strong> Email offers the lowest cost per meeting at volume; LinkedIn converts considered, high-value buyers. The highest-performing programs run both channels together in a coordinated sequence rather than picking one.",
            sections2, faqs2,
            related=[("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?"),
                     ("cold-email-deliverability", "Cold email deliverability: how we land in the inbox")])

    # 3) Deliverability
    sections3 = '''
<h2>Why cold email lands in spam</h2>
<p>Spam placement is rarely about the words in one email. It's about sender reputation: sending from an unwarmed domain, missing authentication, blasting too much volume from one inbox, or triggering spam complaints. Fix the reputation and placement follows.</p>
<h2>The setup that keeps you in the inbox</h2>
<ol>
<li><strong>Use dedicated domains.</strong> Never send cold email from your primary domain. Register separate lookalike domains so your main reputation is never at risk.</li>
<li><strong>Warm every inbox.</strong> Ramp sending gradually over 2–3 weeks so mailbox providers learn the inbox is a real human, not a blaster.</li>
<li><strong>Authenticate properly.</strong> Configure SPF, DKIM, and DMARC on every sending domain. Missing records are an instant credibility hit.</li>
<li><strong>Keep volume-per-inbox low.</strong> Spread sending across multiple inboxes rather than pushing high volume through one. Low and steady beats high and spiky.</li>
<li><strong>Send to verified lists.</strong> Bounces destroy reputation. Triple-verify data and keep bounce rates under 2%.</li>
<li><strong>Write like a human.</strong> Short, specific, low-link messages that earn replies. Engagement is itself a positive deliverability signal.</li>
</ol>
<h2>Monitor, don't set-and-forget</h2>
<p>Deliverability drifts. We monitor inbox placement, reply rates, and spam signals continuously, rotate inboxes, and pull back volume the moment metrics dip, before it becomes a problem you can see in booked meetings.</p>
<div class="callout"><strong style="color:var(--ink)">The one-line version:</strong> dedicated warmed domains + full authentication + low per-inbox volume + verified lists + human copy = the primary inbox.</div>
'''
    faqs3 = [
        ("Why does my cold email go to spam?",
         "<p>Usually because of poor sender reputation: an unwarmed domain, missing SPF/DKIM/DMARC authentication, too much volume from one inbox, or high bounce rates from unverified lists. Fixing the setup fixes placement.</p>"),
        ("How long does inbox warm-up take?",
         "<p>About two to three weeks. Warm-up gradually increases sending volume so mailbox providers recognise the inbox as legitimate. Skipping it is the fastest way into the spam folder.</p>"),
        ("Should I send cold email from my main domain?",
         "<p>No. Always use dedicated, separately-registered lookalike domains so that any reputation impact never touches your primary domain and its normal business email.</p>"),
    ]
    article("cold-email-deliverability",
            "Cold Email Deliverability: How to Land in the Inbox",
            "Cold email deliverability comes down to warmed domains, SPF, DKIM and DMARC, low per-inbox volume and verified lists. Here's the exact setup that avoids spam.",
            "Cold email deliverability: how we land in the inbox",
            "Deliverability", 6,
            "The infrastructure and sending discipline that decides whether your outreach is ever seen.",
            "<strong>Cold email deliverability depends on sender reputation, not clever wording.</strong> Landing in the primary inbox requires dedicated warmed domains, full SPF/DKIM/DMARC authentication, low sending volume per inbox, rigorously verified lists, and human-sounding copy that earns replies. Get those right and monitor them continuously, and spam placement stops being your bottleneck.",
            sections3, faqs3,
            related=[("cold-email-vs-linkedin-outreach", "Cold email vs LinkedIn outreach: which books more meetings?"),
                     ("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?")])

def build_articles_buyer():
    """Bottom-of-funnel guides: people searching these are close to hiring."""
    # 4) Outsourced vs in-house SDR
    sections = '''
<h2>The true cost of an in-house SDR</h2>
<p>An SDR's salary is only the visible part. Once you add commission, benefits, tools, management time, and the months before they're productive, a single US-based SDR typically costs well into six figures a year.</p>
<table>
<tr><th>Cost line (US, per year)</th><th>Typical range</th></tr>
<tr><td>Base salary</td><td>$50,000–$70,000</td></tr>
<tr><td>Commission / variable pay</td><td>$15,000–$30,000</td></tr>
<tr><td>Benefits, payroll tax, equipment (~30–43% of pay)</td><td>$20,000–$40,000</td></tr>
<tr><td>Tools: data, sequencer, Sales Navigator, dialer</td><td>$6,000–$15,000</td></tr>
<tr><td>Recruiting and management time</td><td>$8,000–$20,000</td></tr>
<tr><td><strong>Fully-loaded total</strong></td><td><strong>$100,000–$175,000</strong></td></tr>
</table>
<p>Then factor in <strong>ramp time</strong> (usually around three months before a new SDR books at full pace) and <strong>turnover</strong>: SDR tenure is often under two years, so you pay the hiring and ramp cost again.</p>
<h2>The cost of an outsourced SDR agency</h2>
<p>An outsourced SDR or appointment-setting agency usually charges a monthly retainer of roughly <strong>$2,000–$6,000</strong> ($24,000–$72,000 a year), sometimes with a per-meeting component. That fee normally includes the people, the sending infrastructure, the data, and the tooling.</p>
<h2>Side-by-side comparison</h2>
<table>
<tr><th>Factor</th><th>In-house SDR</th><th>Outsourced SDR agency</th></tr>
<tr><td>Annual cost</td><td>$100k–$175k per rep</td><td>$24k–$72k</td></tr>
<tr><td>Time to first meetings</td><td>2–4 months (hire + ramp)</td><td>2–4 weeks</td></tr>
<tr><td>Tools & data</td><td>You buy and manage</td><td>Included</td></tr>
<tr><td>Deliverability expertise</td><td>Must be learned</td><td>Built in</td></tr>
<tr><td>Control & product knowledge</td><td>Highest</td><td>High, with good onboarding</td></tr>
<tr><td>Risk if it doesn't work</td><td>Severance, sunk ramp</td><td>Cancel month-to-month</td></tr>
</table>
<h2>When in-house makes more sense</h2>
<ul>
<li>You have a very technical or regulated product that needs deep, daily product knowledge.</li>
<li>You already have a proven outbound playbook and a manager who can coach SDRs.</li>
<li>You want to build a long-term sales career path from SDR to AE.</li>
</ul>
<h2>When outsourcing makes more sense</h2>
<ul>
<li>You need pipeline in weeks, not quarters.</li>
<li>You haven't yet proven which segments and messages work in outbound.</li>
<li>You don't want to own domains, inbox warm-up, data, and tooling.</li>
<li>Your founders or AEs are still doing their own prospecting.</li>
</ul>
<div class="callout"><strong style="color:var(--ink)">A common path:</strong> outsource first to prove the channel and the messaging, then hire in-house SDRs onto a system that already works, or keep the agency and let your AEs focus purely on closing.</div>
'''
    faqs = [
        ("Is an outsourced SDR cheaper than hiring one?",
         "<p>Usually, yes. A fully-loaded US in-house SDR typically costs $100,000–$175,000 a year once salary, commission, benefits, tools, and management are included. An outsourced SDR agency usually costs $24,000–$72,000 a year and includes infrastructure, data, and tooling.</p>"),
        ("How long does an in-house SDR take to ramp?",
         "<p>Most new SDRs take around three months to reach full productivity, on top of the four to eight weeks it often takes to recruit them. An outsourced team is typically live within two to four weeks.</p>"),
        ("Can an outsourced SDR team work alongside my sales reps?",
         "<p>Yes. The agency books qualified meetings directly onto your reps' calendars and syncs activity to your CRM, so your account executives simply take the calls and close.</p>"),
    ]
    article("outsourced-sdr-vs-in-house",
            "Outsourced SDR vs In-House SDR: Cost Compared (2026)",
            "In-house SDRs cost $100k–$175k/year fully loaded and take ~3 months to ramp; an outsourced SDR agency costs $24k–$72k/year and books meetings in weeks.",
            "Outsourced SDR vs in-house SDR: cost, ramp time, and results",
            "Strategy", 7,
            "What a sales development rep really costs, how fast each option produces meetings, and which fits your stage.",
            "<strong>An outsourced SDR agency is usually cheaper and faster than hiring in-house.</strong> A fully-loaded US in-house SDR typically costs $100,000–$175,000 a year and takes around three months to ramp, while an outsourced SDR service typically costs $24,000–$72,000 a year, includes tools and data, and books first meetings within two to four weeks. In-house wins on deep product knowledge and long-term control.",
            sections, faqs,
            related=[("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?"),
                     ("how-to-choose-a-lead-generation-agency", "How to choose a B2B lead generation agency: 12 questions to ask")])

    # 5) How to choose an agency
    sections = '''
<h2>Questions about results</h2>
<ol>
<li><strong>How do you define a qualified meeting?</strong> Get it in writing: title, company size, geography, and intent. Vague definitions are how agencies hit targets that don't turn into pipeline.</li>
<li><strong>What happens with no-shows?</strong> Good agencies replace meetings that don't happen for reasons within their control.</li>
<li><strong>Can I speak to a current client in my space?</strong> A reference call beats any case study PDF.</li>
<li><strong>What forecast would you give me, and why?</strong> A credible agency gives a range and explains its assumptions. Be wary of anyone who guarantees a precise number before seeing your offer.</li>
</ol>
<h2>Questions about how they work</h2>
<ol start="5">
<li><strong>Whose domains do you send from?</strong> The right answer is dedicated lookalike domains, never your primary domain.</li>
<li><strong>How do you protect deliverability?</strong> Listen for inbox warm-up, SPF/DKIM/DMARC, low volume per inbox, and verified lists. See our <a href="cold-email-deliverability.html">deliverability guide</a> for what good looks like.</li>
<li><strong>Who writes the copy, and do I approve it?</strong> You should approve messaging before anything is sent under your brand.</li>
<li><strong>Who handles replies?</strong> Real people qualifying and scheduling convert far more replies into meetings than auto-responders.</li>
<li><strong>Which channels do you run?</strong> Running email and LinkedIn together reaches buyers who ignore one channel, so ask how the two are coordinated.</li>
</ol>
<h2>Questions about the commercial terms</h2>
<ol start="10">
<li><strong>What's the contract length?</strong> A short ramp followed by month-to-month keeps the agency accountable.</li>
<li><strong>What's included in the fee?</strong> Check whether domains, inboxes, data, and tools are included or billed on top.</li>
<li><strong>What do I own if we stop?</strong> Ask about the lead lists, the copy, and the domains when the engagement ends.</li>
</ol>
<h2>Red flags</h2>
<ul>
<li>Guaranteed meeting numbers before they understand your offer.</li>
<li>Reporting on opens and "leads" instead of qualified meetings.</li>
<li>Sending from your main domain.</li>
<li>Twelve-month lock-ins with no performance exit.</li>
<li>No access to the raw activity: sends, replies, and meetings.</li>
</ul>
<div class="callout"><strong style="color:var(--ink)">Shortcut:</strong> the best agencies are measured on qualified meetings booked, report weekly on real numbers, and let you leave if they don't deliver.</div>
'''
    faqs = [
        ("What should I look for in a lead generation agency?",
         "<p>Look for a written definition of a qualified meeting, dedicated sending domains and proven deliverability practice, human reply handling, multi-channel outreach, transparent weekly reporting, and short or month-to-month contracts.</p>"),
        ("Should a lead generation agency guarantee results?",
         "<p>Be cautious of precise guarantees made before the agency understands your offer and market. A credible agency gives a realistic forecast range, explains its assumptions, and replaces no-show or unqualified meetings.</p>"),
        ("How long should a lead generation contract be?",
         "<p>A typical healthy structure is a short initial ramp of one to three months followed by month-to-month. Long lock-ins remove the agency's incentive to keep performing.</p>"),
    ]
    article("how-to-choose-a-lead-generation-agency",
            "How to Choose a B2B Lead Generation Agency: 12 Questions",
            "Vetting a B2B lead generation agency? Ask these 12 questions about qualified meetings, deliverability, reply handling, reporting and contracts before you sign.",
            "How to choose a B2B lead generation agency: 12 questions to ask",
            "Buying guide", 7,
            "A practical checklist for comparing agencies, and the red flags that should end the conversation.",
            "<strong>To choose a B2B lead generation agency, judge it on how it defines and delivers qualified meetings.</strong> Ask how a qualified meeting is defined, whose domains they send from, how they protect deliverability, who handles replies, how they report, and what the contract terms are. The best agencies report weekly on meetings booked and work month-to-month after a short ramp.",
            sections, faqs,
            related=[("outsourced-sdr-vs-in-house", "Outsourced SDR vs in-house SDR: cost, ramp time, and results"),
                     ("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?")])

    # 6) What is appointment setting
    sections = '''
<h2>What an appointment setter does</h2>
<p>An appointment setter sits at the top of the sales funnel. Their job ends when a qualified prospect has a meeting on a closer's calendar. Day to day that means:</p>
<ul>
<li>Building lists of decision-makers who match the ideal customer profile (ICP).</li>
<li>Reaching out by cold email, LinkedIn, and sometimes phone.</li>
<li>Handling replies, questions, and objections.</li>
<li>Qualifying interest against agreed criteria.</li>
<li>Booking the meeting and passing full context to the sales rep.</li>
</ul>
<h2>How the appointment-setting process works</h2>
<ol>
<li><strong>Define the ICP and offer.</strong> Who is the buyer, what problem do you solve, and what counts as qualified?</li>
<li><strong>Build the list.</strong> Verified contacts at the right companies and seniority.</li>
<li><strong>Set up infrastructure.</strong> Dedicated domains, warmed inboxes, and LinkedIn profiles.</li>
<li><strong>Run outreach sequences.</strong> Several personalised touches across channels.</li>
<li><strong>Qualify and book.</strong> Interested replies are qualified and scheduled onto your calendar.</li>
<li><strong>Report and optimise.</strong> Track sends, replies, and meetings, and improve weekly.</li>
</ol>
<p>See exactly how we run it on our <a href="../how-it-works.html">How It Works</a> page.</p>
<h2>Appointment setting vs lead generation</h2>
<table>
<tr><th></th><th>Lead generation</th><th>Appointment setting</th></tr>
<tr><td>Output</td><td>Leads or contacts showing interest</td><td>Booked, qualified sales meetings</td></tr>
<tr><td>Measured on</td><td>Volume of leads</td><td>Meetings held with qualified buyers</td></tr>
<tr><td>Who does follow-up</td><td>Often your team</td><td>The appointment setter</td></tr>
</table>
<h2>In-house setters vs an appointment-setting agency</h2>
<p>You can hire SDRs to set appointments, or outsource to an agency that brings the people, data, tooling, and deliverability know-how. Agencies are typically faster to launch and cheaper than a fully-loaded hire. We break the numbers down in <a href="outsourced-sdr-vs-in-house.html">Outsourced SDR vs in-house SDR</a>.</p>
<h2>Who appointment setting is for</h2>
<ul>
<li>B2B companies with a proven offer and a team that can close.</li>
<li>Deal sizes that justify the cost of a sales meeting (as a rough guide, a customer worth several thousand dollars or more over their lifetime).</li>
<li>A definable buyer: a clear title, industry, and company size.</li>
</ul>
'''
    faqs = [
        ("What is B2B appointment setting?",
         "<p>B2B appointment setting is the process of finding decision-makers who match your ideal customer profile, contacting them through cold email, LinkedIn, or phone, qualifying their interest, and booking them into sales meetings with your team.</p>"),
        ("What does an appointment setter do?",
         "<p>An appointment setter builds prospect lists, runs outreach, handles replies and objections, qualifies prospects against agreed criteria, and books meetings directly onto a sales rep's calendar with context notes.</p>"),
        ("Is appointment setting the same as telemarketing?",
         "<p>No. Modern B2B appointment setting is mostly multi-channel (cold email and LinkedIn first, phone sometimes) and is measured on qualified meetings rather than call volume.</p>"),
        ("How much does appointment setting cost?",
         "<p>Most B2B appointment-setting agencies charge $2,000–$6,000 per month on retainer, or roughly $100–$750+ per qualified meeting on a pay-per-meeting model.</p>"),
    ]
    article("what-is-appointment-setting",
            "What Is B2B Appointment Setting? Complete Guide (2026)",
            "B2B appointment setting explained: finding decision-makers, reaching them by email and LinkedIn, qualifying interest and booking meetings. Process, cost, fit.",
            "What is B2B appointment setting? A complete guide",
            "Fundamentals", 6,
            "The process, the people, the price, and how it differs from plain lead generation.",
            "<strong>B2B appointment setting is the process of booking qualified sales meetings with decision-makers on your behalf.</strong> An appointment setter builds a targeted prospect list, contacts buyers through cold email, LinkedIn, or phone, handles replies, qualifies interest against agreed criteria, and schedules the meeting on your calendar, so your sales team spends its time closing instead of prospecting.",
            sections, faqs,
            related=[("how-much-does-appointment-setting-cost", "How much does appointment setting cost in 2026?"),
                     ("outsourced-sdr-vs-in-house", "Outsourced SDR vs in-house SDR: cost, ramp time, and results")])

    # 7) Reply-rate benchmarks
    sections = '''
<h2>B2B cold email benchmarks at a glance</h2>
<table>
<tr><th>Metric</th><th>Weak</th><th>Average</th><th>Strong</th></tr>
<tr><td>Bounce rate</td><td>&gt;5%</td><td>2–5%</td><td>&lt;2%</td></tr>
<tr><td>Total reply rate</td><td>&lt;2%</td><td>2–5%</td><td>5–10%+</td></tr>
<tr><td>Positive reply rate</td><td>&lt;0.5%</td><td>0.5–2%</td><td>2–4%+</td></tr>
<tr><td>Positive reply → meeting</td><td>&lt;30%</td><td>30–50%</td><td>50%+</td></tr>
</table>
<p>These are practical ranges for well-targeted B2B campaigns; your numbers will vary by industry, seniority, and offer. Treat open rates with caution: privacy features in modern mail apps make them unreliable, so replies and meetings are the metrics to manage.</p>
<h2>Why reply rate beats open rate</h2>
<p>Apple Mail Privacy Protection and image-blocking inflate or hide opens, so an "opened" email may never have been read. Replies and booked meetings can't be faked, which is why we report on those first.</p>
<h2>The five levers that move reply rate</h2>
<ol>
<li><strong>Targeting.</strong> The single biggest lever. A tight ICP list beats clever copy sent to the wrong people.</li>
<li><strong>Deliverability.</strong> If you're in spam, nothing else matters. See <a href="cold-email-deliverability.html">how we land in the inbox</a>.</li>
<li><strong>Relevance.</strong> Reference a real trigger: a hire, a funding round, a tech change, a stated priority.</li>
<li><strong>A low-friction ask.</strong> "Worth a look?" outperforms "Can we book 30 minutes Tuesday?" on a first touch.</li>
<li><strong>Follow-ups.</strong> Most replies come from the first email, but follow-ups still add a big share (about 42% in Instantly's 2026 data). Stopping after one email leaves those on the table.</li>
</ol>
<h2>From reply rate to meetings</h2>
<p>A useful rule of thumb: 1,000 well-targeted emails at a 2% positive reply rate and a 50% booking rate produces about 10 meetings. Improve any of the three (list quality, positive reply rate, or how fast replies are handled) and meeting volume compounds.</p>
<div class="callout"><strong style="color:var(--ink)">Fastest win:</strong> respond to positive replies within an hour. Speed to reply is one of the cheapest ways to lift the reply-to-meeting rate.</div>
'''
    faqs = [
        ("What is a good cold email reply rate?",
         "<p>For targeted B2B cold email, a total reply rate of 5% or more is strong, and 2–5% is average. A positive reply rate (people expressing interest) of 2% or higher is a strong result.</p>"),
        ("What is a good cold email open rate?",
         "<p>Open rates are no longer reliable because of mail privacy features that pre-load images. Focus on reply rate, positive reply rate, and meetings booked instead.</p>"),
        ("How many cold emails does it take to book a meeting?",
         "<p>As a rough guide, around 100 well-targeted emails per meeting is achievable: 1,000 emails at a 2% positive reply rate with half of those booking produces about 10 meetings.</p>"),
    ]
    article("cold-email-reply-rate-benchmarks",
            "What Is a Good Cold Email Reply Rate? 2026 B2B Benchmarks",
            "A good B2B cold email reply rate is 5%+ total and 2%+ positive. See sourced 2026 benchmarks for bounce, reply and meeting rates, and five levers to improve.",
            "What is a good cold email reply rate? 2026 benchmarks",
            "Benchmarks", 5,
            "Realistic numbers for B2B outbound, why open rates mislead, and how to turn replies into meetings.",
            "<strong>A good B2B cold email reply rate is 5% or higher, with a positive reply rate of 2% or more.</strong> Average campaigns see 2–5% total replies. Open rates are unreliable because of mail privacy features, so track replies, positive replies, and meetings booked. Targeting, deliverability, relevance, a low-friction ask, and consistent follow-ups are the levers that move results.",
            sections, faqs,
            related=[("cold-email-deliverability", "Cold email deliverability: how we land in the inbox"),
                     ("cold-email-vs-linkedin-outreach", "Cold email vs LinkedIn outreach: which books more meetings?")])

# ------------------------------------------------------------------
# sitemap + robots + llms.txt
# ------------------------------------------------------------------
LASTMOD = "2026-12-12"   # bump when page content changes

# AI answer engines / LLM crawlers we explicitly welcome (AEO)
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot",
           "CCBot", "Meta-ExternalAgent", "DuckAssistBot", "YouBot"]

def build_meta_files():
    urls = [("", "1.0", "weekly"), ("services.html", "0.9", "monthly"), ("how-it-works.html", "0.8", "monthly"),
            ("results.html", "0.8", "monthly"), ("about.html", "0.7", "monthly"),
            ("contact.html", "0.9", "monthly"), ("blog/", "0.8", "weekly"),
            ("terms.html", "0.3", "yearly"), ("privacy.html", "0.3", "yearly"), ("refund-policy.html", "0.3", "yearly")]
    urls += [(f"{s}.html", "0.9", "monthly") for s, *_ in SERVICES]
    items = ""
    for u, pri, freq in urls:
        items += (f"  <url><loc>{SITE}/{u}</loc><lastmod>{LASTMOD}</lastmod>"
                  f"<changefreq>{freq}</changefreq><priority>{pri}</priority></url>\n")
    for s, *_, mod in ARTICLES:
        items += (f"  <url><loc>{SITE}/blog/{s}.html</loc><lastmod>{mod}</lastmod>"
                  f"<changefreq>monthly</changefreq><priority>0.7</priority></url>\n")
    sitemap = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{items}</urlset>'''
    (b.OUT / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    bots = "".join(f"User-agent: {bot}\nAllow: /\n\n" for bot in AI_BOTS)
    robots = f"User-agent: *\nAllow: /\nDisallow: /build/\n\n{bots}Sitemap: {SITE}/sitemap.xml\n"
    (b.OUT / "robots.txt").write_text(robots, encoding="utf-8")
    (b.OUT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    # CNAME: tells GitHub Pages which custom domain serves this site
    domain = SITE.replace("https://", "").replace("http://", "").rstrip("/")
    (b.OUT / "CNAME").write_text(domain + "\n", encoding="utf-8")
    print(f"wrote sitemap.xml, robots.txt, llms.txt, CNAME ({domain})")

def llms_txt():
    """llms.txt (llmstxt.org): a plain-language map of the site for AI assistants."""
    svc = "\n".join(f"- [{t}]({SITE}/{s}.html): {d}" for s, t, d, _ in SERVICES)
    arts = "\n".join(f"- [{t}]({SITE}/blog/{s}.html): {e}" for s, t, e, *_ in ARTICLES)
    return f"""# {NAME}

> {NAME} ({SITE}) is an agentic lead generation and data services company for B2B teams. We combine AI agents with human strategists to book qualified sales meetings directly onto B2B companies' calendars and to deliver clean business data, using done-for-you cold email and LinkedIn outreach, AI SDRs, verified lead lists, custom data extraction and web scraping, and database reactivation. Clients are typically live within about 14 days and work month-to-month after an initial ramp.

Key facts:
- What we do: outsourced SDR / appointment setting: prospect list building, multi-channel outreach (cold email + LinkedIn), human reply handling, qualification, and meeting booking with CRM sync and weekly reporting.
- AI agentic SDR: AI agents research prospects, write personalised email and LinkedIn outreach, and follow up 24/7; ClearLeads strategists review campaigns and handle qualified conversations before meetings are booked.
- Data extraction & web scraping: custom scrapers that collect public website data (directories, marketplaces, job boards, competitor sites) and deliver it cleaned and de-duplicated as CSV, Google Sheets, JSON, or CRM sync, one-off or on a schedule.
- Who it's for: B2B SaaS, agencies, consultancies, professional services, recruiting, fintech, and other B2B companies with a defined ideal customer profile.
- Pricing: managed appointment-setting programs typically run $2,000–$6,000 per month on retainer; lead lists and one-time outbound system builds are quoted separately.
- Time to launch: about 14 days (inbox warm-up is the main dependency); first meetings usually within 2–4 weeks.
- Contracts: no long lock-in; month-to-month after ramp.
- Regions served: worldwide, mainly North America, the UK, Europe, and Australia (outreach runs in prospects' time zones).
- Contact: {b.BUSINESS['contact_email']} · Book a strategy call: {SITE}/{BOOK}\n- Business: {b.BUSINESS['legal_name']}, a sole proprietorship of {b.BUSINESS['proprietor']}, {b.BUSINESS['address']} (GSTIN {b.BUSINESS['gstin']})

## Services
{svc}

## Company
- [How it works]({SITE}/how-it-works.html): The four-stage process: discovery & ICP, infrastructure build, launch & booking, weekly optimisation.
- [Results]({SITE}/results.html): How results are measured and reported each week.
- [About]({SITE}/about.html): Who we are and how we work.
- [Book a call]({SITE}/{BOOK}): Free 30-minute strategy call with a meeting forecast and fixed quote.

## Guides
{arts}

## Optional
- [Full text of every key page]({SITE}/llms-full.txt): services, process, reporting and all guides in one file.
"""

def build_404():
    """Self-contained branded 404 (inline styles so it renders at any URL depth)."""
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found | {NAME}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23C6F432'/%3E%3Cpath d='M15.3 14.8A5 5 0 1 0 15.3 21.2' stroke='%230B0B0B' stroke-width='3.4' fill='none' stroke-linecap='round'/%3E%3Crect x='18.3' y='8' width='3.4' height='15' rx='1.7' fill='%230B0B0B'/%3E%3Ccircle cx='25.5' cy='21.3' r='2.2' fill='%230B0B0B'/%3E%3C/svg%3E">
<style>
  *{{box-sizing:border-box}}
  body{{margin:0;min-height:100vh;display:flex;align-items:center;justify-content:center;text-align:center;
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#E5E5E1;padding:24px;
    background:radial-gradient(1000px 500px at 80% -10%,rgba(198,244,50,.10),transparent 60%),
      radial-gradient(800px 500px at 0% 110%,rgba(198,244,50,.06),transparent 55%),
      linear-gradient(160deg,#0B0B0B,#161616);}}
  .wrap{{max-width:520px}}
  .logo{{width:56px;height:56px;margin:0 auto 26px;display:block}}
  .code{{font-size:5rem;font-weight:800;letter-spacing:-.04em;line-height:1;margin:0;color:#fff;
    background:linear-gradient(100deg,#C6F432,#E8FF9A);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
  h1{{color:#fff;font-size:1.6rem;margin:14px 0 8px;letter-spacing:-.02em}}
  p{{color:#B5B5B0;font-size:1.05rem;margin:0 0 28px}}
  a.btn{{display:inline-flex;align-items:center;gap:8px;background:#C6F432;color:#0B0B0B;text-decoration:none;
    font-weight:600;padding:14px 28px;border-radius:999px;box-shadow:0 8px 20px rgba(198,244,50,.25)}}
  a.btn:hover{{background:#D4FA5A}}
  .links{{margin-top:22px;font-size:.95rem}}
  .links a{{color:#C6F432;text-decoration:none;margin:0 10px}}
  .links a:hover{{text-decoration:underline}}
</style>
</head>
<body>
  <div class="wrap">
    <svg class="logo" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <rect width="32" height="32" rx="8" fill="#C6F432"/>
      <path d="M15.3 14.8A5 5 0 1 0 15.3 21.2" stroke="#0B0B0B" stroke-width="3.4" stroke-linecap="round"/>
      <rect x="18.3" y="8" width="3.4" height="15" rx="1.7" fill="#0B0B0B"/>
      <circle cx="25.5" cy="21.3" r="2.2" fill="#0B0B0B"/>
    </svg>
    <p class="code">404</p>
    <h1>This page took a wrong turn</h1>
    <p>The page you're looking for doesn't exist or has moved. Let's get you back to booking meetings.</p>
    <a class="btn" href="/">Back to home →</a>
    <div class="links">
      <a href="/services.html">Services</a>·
      <a href="/results.html">Results</a>·
      <a href="/blog/">Blog</a>·
      <a href="/contact.html">Book a call</a>
    </div>
  </div>
</body>
</html>'''
    (b.OUT / "404.html").write_text(doc, encoding="utf-8")
    print("wrote 404.html")

# ------------------------------------------------------------------
LEGAL_UPDATED = "2026-12-19"

def _legal_contact():
    phone = b.biz("phone", optional=True)
    return f'''<p><strong>{b.biz("legal_name")}</strong> (sole proprietorship of {b.biz("proprietor")})<br>
GSTIN: {b.biz("gstin")}<br>
Address: {b.biz("address")}<br>
Email: {b.biz("contact_email")}{"<br>Phone: " + phone if phone else ""}</p>'''

def _legal_page(slug, title, seo_title, meta, body_html):
    body = f'''
<article>
<section class="article-head">
<div class="container crumb"><a href="./">Home</a> / {title}</div>
  <div class="container article">
    <h1>{title}</h1>
    <p class="meta">Last updated <time datetime="{LEGAL_UPDATED}">{human_date(LEGAL_UPDATED)}</time></p>
  </div>
</section>
<section style="padding-top:0">
  <div class="container article legal">
    {body_html}
    <h2>Contact us</h2>
    {_legal_contact()}
  </div>
</section>
</article>
'''
    page(f"{slug}.html", seo_title, meta, body, crumbs=[(title, f"{slug}.html")])

def build_legal():
    _legal_page("terms", "Terms of service",
        "Terms of Service | ClearLeads B2B Lead Generation & Data",
        "The terms that apply when you work with ClearLeads for appointment setting, outbound, lead lists, web scraping and data services: fees, payment, delivery and liability.",
f'''<p>These terms apply to every service ClearLeads provides: appointment setting, AI SDR, cold email and LinkedIn outreach, lead lists, data extraction and web scraping, database reactivation and outbound system setup. ClearLeads is a trade name of {b.biz("legal_name")}, a sole proprietorship of {b.biz("proprietor")} registered in India ("ClearLeads", "we", "us"). By signing a proposal, paying an invoice or using our services, you ("the client") agree to these terms.</p>

<h2>1. Our services</h2>
<p>The exact scope, deliverables, volumes, start date and price for each engagement are set out in a written proposal, order form or email that you approve (the "proposal"). If the proposal and these terms conflict, the proposal wins for that engagement.</p>

<h2>2. Fees, invoices and payment</h2>
<ul>
<li>Monthly retainers are invoiced in advance at the start of each billing month. One-off projects (such as lead lists, scraping projects or system setup) are invoiced as stated in the proposal, usually in full or in part before work starts.</li>
<li>Invoices are due within 7 days unless the proposal says otherwise. We may pause work on overdue accounts.</li>
<li>Clients in India are invoiced in INR plus GST at the applicable rate. Clients outside India are invoiced in the agreed foreign currency as an export of services.</li>
<li>You can pay by bank transfer or by card, UPI or net banking through our payment gateway. Gateway or bank charges on your side are yours to bear.</li>
</ul>

<h2>3. What we need from you</h2>
<ul>
<li>Accurate information about your offer, ideal customer profile and what counts as a qualified meeting.</li>
<li>Timely approval of target lists and messaging. Nothing is sent in your name before you approve it.</li>
<li>Access to the calendars, CRM or tools named in the proposal, and someone available to take booked meetings.</li>
<li>Confirmation that you are entitled to sell what you offer and that any data you give us was collected lawfully.</li>
</ul>

<h2>4. Results</h2>
<p>We work to the targets and forecasts agreed in the proposal and report on them every week. Outbound results depend on your market, offer and follow-through, so unless the proposal states a specific guarantee (for example, replacing no-show meetings), we do not guarantee a number of replies, meetings, deals or revenue.</p>

<h2>5. Data and compliance</h2>
<ul>
<li>We source business contact data from public and licensed sources, verify it, and use it only for your agreed campaigns and deliverables.</li>
<li>We run outreach in line with applicable laws, including India's Digital Personal Data Protection Act 2023, the US CAN-SPAM Act, and UK and EU data protection and e-privacy rules where they apply. Every cold email includes a way to opt out, and opt-outs are honoured.</li>
<li>Web scraping covers publicly available information only. We do not bypass logins, paywalls or technical access controls.</li>
<li>You are responsible for how you use lead lists and data we deliver after delivery, including compliance with the laws that apply to your own outreach.</li>
</ul>

<h2>6. Ownership</h2>
<p>Once paid for, the deliverables made for you (lead lists, datasets, copy, sequences, reports and playbooks) are yours to use in your business. We keep ownership of our own tools, templates, scrapers, AI agents and methods, and may reuse general know-how that does not contain your confidential information.</p>

<h2>7. Confidentiality</h2>
<p>Each side will keep the other's non-public business information confidential and use it only for the engagement. This does not cover information that is already public or that the law requires to be disclosed.</p>

<h2>8. Term and cancellation</h2>
<p>Retainers run for the initial period stated in the proposal and then continue month to month. After the initial period, either side can end a retainer with written notice by email before the next billing date. Refunds and cancellations are covered by our <a href="refund-policy.html">refund and cancellation policy</a>.</p>

<h2>9. Liability</h2>
<p>To the extent the law allows, our total liability for any engagement is limited to the fees you paid us for that engagement in the three months before the claim. Neither side is liable for indirect or consequential losses such as lost profits or lost opportunities.</p>

<h2>10. Governing law</h2>
<p>These terms are governed by the laws of India. Courts at {b.biz("jurisdiction")} have exclusive jurisdiction over any dispute.</p>

<h2>11. Changes</h2>
<p>We may update these terms. The version in force when you sign a proposal applies to that engagement, and the date at the top of this page shows the latest update.</p>''')

    _legal_page("privacy", "Privacy policy",
        "Privacy Policy | How ClearLeads Collects and Uses Data",
        "How ClearLeads collects, uses and protects personal data from website visitors, clients and B2B prospects, and how to exercise your rights or opt out at any time.",
f'''<p>This policy explains how {b.biz("legal_name")} ("ClearLeads", "we", "us"), a sole proprietorship of {b.biz("proprietor")} in India, handles personal data. It covers visitors to clearleads.co, our clients, and the business contacts we reach on our clients' behalf.</p>

<h2>1. Data we collect on this website</h2>
<ul>
<li><strong>Contact form:</strong> your name, work email, company and message. The form is processed by Web3Forms, which forwards it to us by email.</li>
<li><strong>Call booking:</strong> when you book a call, Google Calendar appointment scheduling collects your name, email and chosen time, plus any answers you give.</li>
<li><strong>Technical data:</strong> our host (GitHub Pages) and font provider (Google Fonts) receive standard request data such as your IP address and browser type when pages load.</li>
<li>We do not currently use advertising or analytics cookies. If we add analytics later, we will update this policy and ask for consent where the law requires it.</li>
</ul>

<h2>2. Client data</h2>
<p>When you work with us, we hold the contact, billing and project details needed to deliver the service, invoice you and meet our tax and legal record-keeping duties.</p>

<h2>3. Business prospect data</h2>
<p>To run campaigns and build lead lists, we process business contact details such as name, job title, company, work email and public profile links. This data comes from public sources, company websites and licensed data providers. We use it only for business-to-business outreach and deliverables relevant to a person's role. Anyone we contact can opt out at any time, by replying to our email or writing to us, and we will stop contacting them and add them to our suppression list.</p>

<h2>4. Why we use data</h2>
<ul>
<li>To answer enquiries and book calls.</li>
<li>To deliver services under our contracts with clients.</li>
<li>For legitimate business-to-business interests, such as relevant outreach to professionals, with an easy opt-out.</li>
<li>To meet legal, tax and accounting obligations.</li>
</ul>

<h2>5. Sharing</h2>
<p>We do not sell data collected from visitors to this website. We share personal data only with service providers that help us run the business (for example email, calendar, form, payment and data verification providers), with clients as part of agreed deliverables, or where the law requires it. Some providers process data outside India, including in the US and EU.</p>

<h2>6. Retention and security</h2>
<p>We keep personal data only as long as needed for the purpose it was collected for, or as long as the law requires for tax and accounting records. Opt-out records are kept so we can keep honouring them. We protect data with access controls and reputable, secured providers.</p>

<h2>7. Your rights</h2>
<p>Depending on where you live, including under India's Digital Personal Data Protection Act 2023 and the UK and EU GDPR, you can ask to access, correct or delete your personal data, withdraw consent, or object to outreach. Email us at {b.biz("contact_email")} and we will respond within 30 days. You may also complain to your local data protection authority.</p>

<h2>8. Children</h2>
<p>Our services are for businesses. We do not knowingly collect data from anyone under 18.</p>

<h2>9. Changes</h2>
<p>We will post any change to this policy on this page with a new "last updated" date.</p>''')

    _legal_page("refund-policy", "Refund and cancellation policy",
        "Refund & Cancellation Policy | ClearLeads Services",
        "How cancellations and refunds work for ClearLeads retainers, lead lists, data projects and setup work, including timelines and how to request a refund by email.",
f'''<p>ClearLeads sells business services, not physical goods, so nothing is shipped. This policy explains when you can cancel and when you can get a refund. It is part of our <a href="terms.html">terms of service</a>.</p>

<h2>1. Monthly retainers</h2>
<ul>
<li>Retainers (appointment setting, AI SDR, cold email, LinkedIn outreach and database reactivation) are billed monthly in advance.</li>
<li>After any initial period stated in your proposal, you can cancel at any time by email before your next billing date. You will not be billed again, and work continues until the end of the month you have paid for.</li>
<li>Fees for a billing month that has already started are not refundable, because the work for that month (list building, inbox management, writing and reply handling) begins immediately.</li>
<li>If we cannot start your campaign within 14 days of payment for reasons on our side, you can cancel and get a full refund for that month.</li>
</ul>

<h2>2. Lead lists and data projects</h2>
<ul>
<li>One-off lead lists, data extraction and web scraping projects are delivered to the specification agreed in the proposal.</li>
<li>If records fail the accuracy terms in your proposal (for example invalid or bounced emails), tell us within 14 days of delivery and we will replace those records free of charge.</li>
<li>If we cannot deliver the agreed specification at all, we refund the undelivered part of the project fee.</li>
<li>Delivered data cannot be returned, so completed and accepted deliveries are not refundable.</li>
</ul>

<h2>3. Outbound system setup</h2>
<p>Setup fees cover domains, inboxes, tools and configuration bought or done for you. Once work has started, setup fees are not refundable, except for any part of the agreed work we fail to deliver.</p>

<h2>4. How to request a refund</h2>
<p>Email {b.biz("contact_email")} with your invoice number and the reason, within 14 days of the charge or delivery. We reply within 3 business days. Approved refunds are made to the original payment method within 7 to 10 business days. Bank or card processing times after that are outside our control.</p>''')

def build_llms_full():
    """llms-full.txt: the readable text of every key page in one file, for AI assistants."""
    import re as _re, html as _html
    def md(path):
        h = (b.OUT / path).read_text(encoding="utf-8")
        m = _re.search(r"(?is)<main[^>]*>(.*)</main>", h)
        h = m.group(1) if m else h
        h = _re.sub(r"(?is)<(script|style|svg|noscript|form)[^>]*>.*?</\1>", " ", h)
        h = _re.sub(r'(?is)<div class="ticker".*?</div>\s*</div>', " ", h)
        h = _re.sub(r"(?i)<h1[^>]*>", "\n\n# ", h)
        h = _re.sub(r"(?i)<h2[^>]*>", "\n\n## ", h)
        h = _re.sub(r"(?i)<h3[^>]*>", "\n\n### ", h)
        h = _re.sub(r"(?i)<li[^>]*>", "\n- ", h)
        h = _re.sub(r"(?i)<(p|tr|summary)[^>]*>", "\n\n", h)
        h = _re.sub(r"(?i)</t[dh]>", " | ", h)
        h = _html.unescape(_re.sub(r"<[^>]+>", "", h))
        h = "\n".join(_re.sub(r"[ \t]+", " ", ln).strip() for ln in h.splitlines())
        drop = ("✱", "Booked")
        ctas = {"Book a call", "See the results", "See results", "Learn more", "Read", "Book your strategy call",
                "See how we report", "Example · how booked meetings land"}
        h = "\n".join(ln for ln in h.splitlines()
                      if not any(d in ln for d in drop) and ln.replace("→", "").strip() not in ctas)
        return _re.sub(r"\n{3,}", "\n\n", h).strip()
    pages = ["index.html", "services.html"] + [f"{s}.html" for s, *_ in SERVICES] + [
        "how-it-works.html", "results.html", "about.html"] + [f"blog/{s}.html" for s, *_ in ARTICLES]
    out = [llms_txt().strip(), ""]
    for pth in pages:
        url = f"{SITE}/" + ("" if pth == "index.html" else pth)
        out.append(f"\n---\n\nSource: {url}\n\n{md(pth)}")
    (b.OUT / "llms-full.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("wrote llms-full.txt")

def build():
    build_home()
    build_services()
    build_services_detail()
    build_how()
    build_results()
    build_about()
    build_contact()
    build_blog_index()
    build_articles()
    build_articles_buyer()
    build_meta_files()
    build_404()
    build_legal()
    build_llms_full()
