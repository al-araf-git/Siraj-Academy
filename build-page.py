#!/usr/bin/env python3
"""Writes index.html. Edit the names, batches or text here, then run: npm run build"""
from pathlib import Path

SITE = "https://siraj-academy-coral.vercel.app"  # change this if the site moves to its own domain
PHONE, TEL, WA = "01713-003141", "+8801713003141", "8801713003141"
FB, IG = "https://www.facebook.com/sirajacademy89", "https://www.instagram.com/siraj_academy_issb"
MAP = "https://www.google.com/maps/search/?api=1&query=Siraj+Academy+West+Tejturi+Bazar+Farmgate+Dhaka"

# Newest first: photo, name, force, course, ISSB dates, college
SELECTED = [
 ("ayman","Ayman Aswad","Air Force","95 BAFA Long Course","4 to 8 November 2026","Saint Joseph Higher Secondary School and College"),
 ("samin","Samin Wasif","Army","97 BMA Long Course","9 to 13 October 2026","Saint Joseph Higher Secondary School and College"),
 ("anisha","Anisha Zaman Heya","Army","97 BMA Long Course","30 September to 4 October 2026","Narail Government Victoria College"),
 ("shafayet","Md. Shafayet Biswas","Navy","BN 2027(A) Long Course","13 to 17 September 2026","Adamjee Cantonment College"),
 ("sifat","Sifat Ahmed","Army","97 BMA Long Course","9 to 13 September 2026","Notre Dame College"),
 ("nibir","Monakib Hasan Nibir","Army","97 BMA Long Course","4 to 8 September 2026","Dhaka Residential Model College"),
 ("nafiz","Abdullah Al Nafiz","Army","97 BMA Long Course","19 to 23 August 2026","Bir Shreshtha Munshi Abdur Rouf Public College"),
 ("sakib","Syed Sakib Mahmud Sami","Army","97 BMA Long Course","19 to 23 August 2026","Rajshahi College"),
 ("rohan","Kazi Md Rohan Hossain","Army","97 BMA Long Course","19 to 23 August 2026","BAF Shaheen College, Dhaka"),
 ("mahadi","Mahadi Hasan Tahosin","Navy","BN 2027(A) Long Course","7 to 11 August 2026","Dhaka Residential Model College"),
 ("yeasir","Yeasir Ibna Habib","Army","97 BMA Long Course","25 to 29 July 2026","Gaibandha Government College"),
 ("rahi","Fazlul Nayeem Rahi","Army","97 BMA Long Course","12 to 16 July 2026","Hazi Mohammad Mohsin College, Chattogram"),
]
# Batches now being admitted
BATCHES = [("Army","98 BMA"),("Air Force","96 BAFA"),("Navy","BN 2027(B)")]
VAR = {"Army":"army","Navy":"navy","Air Force":"air"}

def pic(name, alt, w, h, cls="", eager=False):
    return f'<img src="assets/img/{name}.webp" alt="{alt}" width="{w}" height="{h}" class="{cls}"{"" if eager else " loading=lazy"} decoding="async">'

flip = "".join(f'<img src="assets/img/sel-{k}.webp" alt="Siraj Sir shaking hands with {n}, who holds the academy trophy" width="900" height="1019" loading="lazy"{" class=is-on" if i==0 else ""}>' for i,(k,n,*_) in enumerate(SELECTED))
picks = "".join(f'''
        <li><button type="button" class="pick relative block w-full py-1.5 text-left font-display text-[clamp(1.9rem,3.5vw,3.35rem)] leading-none font-extrabold text-moss hover:text-ink" style="--force:var(--color-{VAR[f]})" aria-pressed="{"true" if i==0 else "false"}" data-line="Selected for the {f}, {c}, at the ISSB of {d}." data-college="{s}">{n}</button></li>''' for i,(k,n,f,c,d,s) in enumerate(SELECTED))
batches = "".join(f'<div class="sm:flex sm:items-baseline sm:gap-3"><dt class="text-plaster/80 max-sm:text-base">{f}</dt><dd class="font-display text-[1.7rem] whitespace-nowrap sm:text-3xl leading-none font-extrabold">{b}</dd></div>' for f,b in BATCHES)
f0 = SELECTED[0]
RING = '<svg class="{c}" viewBox="0 0 200 200" fill="none" stroke="currentColor" aria-hidden="true"><circle cx="100" cy="100" r="98.5" stroke-width="3"/><path stroke-width="2.4" d="M100 2v26M100 172v26M2 100h26M172 100h26"/></svg>'

def radio(name, value, label, checked=False):
    return f'<label class="opt"><input type="radio" name="{name}" value="{value}"{" checked" if checked else ""}>{label}</label>'

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Siraj Academy, Farmgate: ISSB and defence admission preparation since 1989</title>
<meta name="description" content="Preparation for the ISSB and the preliminary written and viva exams of the Bangladesh Army, Navy and Air Force. Farmgate, Dhaka. Open every day, 8 AM to 8 PM.">
<meta name="theme-color" content="#2c3122">
<meta property="og:title" content="Siraj Academy, the first defence academy of Bangladesh">
<meta property="og:description" content="ISSB, preliminary written and viva preparation in Farmgate, Dhaka, since 1989.">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/assets/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/logo.png">
<link rel="preload" href="assets/fonts/sofia-sans-extra-condensed-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/img/field-group.webp" as="image">
<link rel="stylesheet" href="assets/css/site.css">
</head>
<body class="bg-paper font-sans text-[1.0625rem] leading-[1.6] text-ink sm:text-lg sm:leading-relaxed antialiased">
<a href="#main" class="absolute -left-[999px] z-50 bg-trophy p-4 font-bold focus:left-0">Skip to content</a>

<header class="sticky top-0 z-40 bg-olive text-white">
  <div class="wrap flex h-14 items-center gap-2 min-[22rem]:gap-4 sm:gap-8 lg:h-18">
    <a href="#main" class="mr-auto flex items-center gap-2 min-[22rem]:gap-3">
      <img src="assets/img/logo.png" alt="" width="48" height="48" class="size-10 lg:size-12">
      <span class="font-display text-[1.35rem] leading-none min-[22rem]:text-[1.6rem] lg:text-[1.75rem] font-extrabold whitespace-nowrap">Siraj Academy</span>
    </a>
    <nav id="nav" aria-label="Main" class="hidden gap-7 max-lg:absolute max-lg:inset-x-0 max-lg:top-full max-lg:flex-col max-lg:gap-0 max-lg:bg-olive-deep max-lg:px-[clamp(1.25rem,4vw,4rem)] max-lg:py-2 max-lg:shadow-xl lg:flex [&.is-open]:flex [&_a]:decoration-trophy [&_a]:decoration-2 [&_a]:underline-offset-8 [&_a:hover]:underline max-lg:[&_a]:py-3 max-lg:[&_a]:text-xl">
      <a href="#test">Try the PPDT</a><a href="#day">A day here</a><a href="#selected">Selected</a><a href="#timetable">Timetable</a><a href="#visit">Visit</a>
    </nav>
    <a href="tel:{TEL}" class="btn min-h-10 bg-trophy px-4 py-1 lg:min-h-11 text-ink hover:bg-white whitespace-nowrap" aria-label="Call {PHONE}">Call<span class="max-sm:hidden">&nbsp;{PHONE}</span></a>
    <button type="button" id="menu" aria-expanded="false" aria-controls="nav" class="-mr-2 min-h-11 px-2 font-bold lg:hidden">Menu</button>
  </div>
</header>

<main id="main">
  <section class="bg-olive text-white">
    <div class="flex flex-col max-sm:h-[calc(100svh-3.5rem)] max-sm:max-h-[46rem] max-sm:min-h-[34rem]">
    <div class="wrap w-full grid items-end gap-x-12 gap-y-4 pt-6 pb-6 sm:gap-y-5 sm:pt-8 sm:pb-9 sm:landscape:max-lg:grid-cols-[minmax(0,6fr)_minmax(0,5fr)] lg:grid-cols-[minmax(0,7fr)_minmax(0,4fr)] lg:pt-10">
      <h1 class="text-[clamp(3.3rem,9.2vw,9rem)] leading-[.86] lg:leading-[.84]">More than 5,000 green cards since 1989</h1>
      <div class="lg:pb-2">
        <p class="max-w-[34rem] text-[1.0625rem] leading-normal text-plaster sm:text-xl">Siraj Academy is the first defence academy of Bangladesh. We prepare candidates for the ISSB, and for the preliminary written and viva exams of the Army, Navy and Air Force.</p>
        <a href="#timetable" class="btn mt-4 bg-trophy text-ink hover:bg-white max-sm:w-full sm:mt-5">Choose your class time</a>
      </div>
    </div>
    <div class="focus min-h-0 flex-1 bg-moss sm:h-[clamp(17rem,58svh,42rem)] sm:flex-none">
      {pic("field-group-haze","",480,395,"",True)}
      <div class="focus-sharp">{pic("field-group","Candidates of the 97 BMA batch standing together after field tasks",1920,1580,"",True)}</div>
      {RING.format(c="focus-ring")}
    </div>
    </div>
    <div class="wrap gap-x-12 gap-y-3 py-6 sm:flex sm:flex-wrap sm:items-baseline">
      <p class="font-bold">Admission is open for</p>
      <dl class="mt-3 grid grid-cols-[auto_auto_auto] justify-between gap-4 sm:mt-0 sm:flex sm:gap-x-12">{batches}</dl>
    </div>
  </section>

  <section id="test" class="wrap py-14 sm:py-20 lg:py-36">
    <div class="grid gap-x-16 gap-y-4 lg:gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-end">
      <h2 class="h-section">You get 30 seconds with a hazy picture</h2>
      <p class="max-w-[36rem]">Then it is gone, and you write the story you saw. This is the picture perception and description test, the PPDT. Our candidates practise it around one long table in Farmgate. Try one here.</p>
    </div>
    <div class="ppdt mt-7 grid bg-olive text-white max-sm:-mx-5 sm:mt-10 sm:grid-cols-2 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]" data-state="idle" id="ppdt">
      <div class="ppdt-frame relative aspect-[6/5] overflow-hidden bg-olive-deep sm:aspect-auto sm:min-h-[26rem] lg:min-h-[36rem]">
        {pic("class-haze","A deliberately blurred black and white picture of several people in a room",520,428,"ppdt-pic absolute inset-0 h-full w-full object-cover")}
        {pic("class-written","A teacher at the whiteboard in front of a class of candidates",1400,1152,"ppdt-real absolute inset-0 h-full w-full object-cover")}
      </div>
      <div class="flex flex-col px-5 py-6 sm:p-6 lg:p-10">
        <div data-on="look write">
          <div class="flex items-center gap-4">
            <svg class="dial size-12 sm:size-16" viewBox="0 0 40 40" fill="none" aria-hidden="true"><circle cx="20" cy="20" r="17" stroke="#59614a" stroke-width="3"/><circle id="dial" cx="20" cy="20" r="17" stroke="#f2b824" stroke-width="3" pathLength="100"/></svg>
            <p class="font-display text-5xl leading-none font-extrabold tabular-nums sm:text-6xl" id="left" role="timer">0:30</p>
          </div>
        </div>
        <p class="sr-only" aria-live="polite" id="say"></p>
        <div data-on="idle" class="my-auto">
          <h3 class="text-[2.4rem] lg:text-5xl">Before you start</h3>
          <p class="mt-3 text-plaster sm:mt-4">Count the people. Notice their age, their mood and what they are doing. When the time is up the picture disappears and you have four minutes to write.</p>
          <button type="button" class="btn mt-5 max-sm:w-full sm:mt-7 bg-trophy text-ink hover:bg-white" data-go="look">Show me the picture</button>
        </div>
        <div data-on="look" class="my-auto">
          <h3 class="mt-5 text-[2.4rem] sm:mt-8 lg:text-5xl">Look carefully</h3>
          <p class="mt-3 text-plaster sm:mt-4">Who is there? What happened just before this moment? What will they do next?</p>
          <button type="button" class="btn mt-5 max-sm:w-full sm:mt-7 border-2 border-plaster hover:bg-white hover:text-ink" data-go="write">I am ready to write</button>
        </div>
        <div data-on="write" class="mt-4 sm:mt-6">
          <label for="story" class="font-bold">What led to the scene, what is happening, and how does it end?</label>
          <textarea id="story" rows="7" class="mt-3 block w-full resize-y bg-paper p-4 text-lg leading-snug text-ink"></textarea>
          <button type="button" class="btn mt-4 bg-trophy text-ink hover:bg-white max-sm:w-full" data-go="done">Finish my story</button>
        </div>
        <div data-on="done" class="my-auto">
          <h3 class="text-[2.4rem] lg:text-5xl">It was a written class at Siraj Academy</h3>
          <p class="mt-4 text-plaster" id="result"></p>
          <blockquote id="mine" class="mt-4 max-h-56 overflow-auto bg-olive-deep p-4 whitespace-pre-wrap empty:hidden"></blockquote>
          <div class="mt-7 flex flex-wrap items-center gap-x-6 gap-y-3"><a href="#timetable" class="btn bg-trophy text-ink hover:bg-white">Practise it in class</a><button type="button" class="link min-h-11 font-bold" data-go="idle">Start again</button></div>
        </div>
      </div>
    </div>
  </section>

  <section id="day" class="day">
    <div class="wrap gap-x-16 py-14 sm:py-20 lg:grid lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:py-36">
      <div class="max-lg:contents">
        <div class="max-lg:contents lg:sticky lg:top-32">
          <h2 class="h-section">The day starts at the lake</h2>
          <p class="mt-5 max-w-[28rem]">We open every day of the week. This is how one runs, from the first pull-up at Dhanmondi Lake to the last question in Farmgate.</p>
          <p class="day-clock bleed sticky top-14 z-10 mt-6 bg-(--sky) py-2 font-display text-[3.4rem] leading-none font-extrabold lg:hidden" aria-hidden="true"><span class="js-clock">7:00</span><span class="js-ampm ml-1.5 text-[.45em]">AM</span></p>
          <p class="day-clock mt-10 font-display text-[clamp(7rem,15vw,15rem)] leading-[.8] font-extrabold max-lg:hidden" aria-hidden="true"><span class="js-clock">7:00</span><span class="js-ampm ml-3 text-[.3em]">AM</span></p>
        </div>
      </div>
      <div class="mt-6 space-y-14 sm:space-y-20 lg:mt-0 lg:space-y-40">
        <article data-from="420" data-to="510">
          <p class="font-display text-[1.7rem] leading-none font-extrabold sm:text-4xl">7:00 to 8:30 AM</p>
          <h3 class="mt-2 text-[clamp(2.2rem,4.4vw,4.2rem)] sm:mt-3">Field exercise at Dhanmondi Lake</h3>
          <div class="mt-6 grid grid-cols-[3fr_2fr] gap-3">
            <div class="drift aspect-[3/4]">{pic("pullup","A candidate doing pull-ups on an outdoor bar",900,1200)}</div>
            <div class="grid grid-rows-2 gap-3"><div class="drift">{pic("bars","A candidate crossing the monkey bars",900,1200)}</div><div class="drift">{pic("situp","A candidate doing sit-ups on an inclined slab",900,1200,"object-[50%_72%]")}</div></div>
          </div>
          <div class="mt-3 aspect-[2/1] overflow-hidden">{pic("field-women","Women candidates of the 97 BMA batch lined up after field tasks",1400,1152,"h-full w-full object-cover object-[50%_80%]")}</div>
          <p class="mt-5 max-w-[40rem]">Every morning. You work through the progressive group task, the half group task and the command task with your batch, then the physical ability test on your own.</p>
        </article>
        <article data-from="510" data-to="1110">
          <p class="font-display text-[1.7rem] leading-none font-extrabold sm:text-4xl">8:30 AM to 6:30 PM</p>
          <h3 class="mt-2 text-[clamp(2.2rem,4.4vw,4.2rem)] sm:mt-3">Four ISSB classes, back to back</h3>
          <div class="drift mt-6 aspect-[4/3]">{pic("ppdt","Candidates around a long table writing their PPDT stories",1400,1143)}</div>
          <p class="mt-5 max-w-[40rem]">You attend one, three days a week, at the hour that suits you. Classes cover the PPDT and the other written tasks, and every candidate gets an individual psychology session.</p>
          <div class="mt-8 grid items-end gap-4 sm:mt-10 sm:gap-6 sm:grid-cols-[3fr_2fr]">
            <div class="drift aspect-[4/3] sm:aspect-square">{pic("viva","A candidate in shirt and tie seated for a practice viva",1200,980,"object-top")}</div>
            <p>The DP viva is practised the way it is held: one chair, shirt and tie, and questions about your life.</p>
          </div>
          <div class="mt-8 grid items-end gap-4 sm:mt-10 sm:gap-6 sm:grid-cols-[2fr_3fr]">
            <p>On Fridays, Saturdays and Sundays there are also preliminary classes for the written exam and viva.</p>
            <div class="drift aspect-[4/3] max-sm:-order-1">{pic("class-board","A preliminary written class with the teacher working at the whiteboard",1400,1152)}</div>
          </div>
        </article>
        <article data-from="1110" data-to="1200">
          <p class="font-display text-[1.7rem] leading-none font-extrabold sm:text-4xl">Until 8:00 PM</p>
          <h3 class="mt-2 text-[clamp(2.2rem,4.4vw,4.2rem)] sm:mt-3">The door stays open</h3>
          <p class="mt-5 max-w-[40rem]">Come up after the last class to ask about admission, or to watch how a session runs before you decide.</p>
        </article>
      </div>
    </div>
  </section>

  <section id="selected" class="py-14 sm:py-20 lg:py-36">
    <div class="wrap">
      <div class="grid gap-x-16 gap-y-4 lg:gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-end">
        <h2 class="h-section"><span class="inline-block">Siraj Sir stays put.</span> <span class="inline-block">The candidates move on.</span></h2>
        <p class="max-w-[34rem]">Same room, same handshake, a new trophy each time. These twelve were selected at the ISSB between July and November 2026. Go through them one by one.</p>
      </div>
      <div class="mt-7 grid gap-x-8 gap-y-8 sm:mt-12 sm:grid-cols-[minmax(0,5fr)_minmax(0,6fr)] lg:gap-x-16">
        <div>
          <div class="sm:sticky sm:top-18 lg:top-24">
            <div class="flip bleed relative aspect-[900/1019] touch-pan-y overflow-hidden bg-plaster max-sm:max-h-[66svh] sm:mx-0 sm:px-0" id="flip">{flip}</div>
            <div class="mt-3 grid grid-cols-[1fr_auto_auto] items-center gap-2 sm:hidden">
              <p class="tabular-nums"><span id="at">1</span> of {len(SELECTED)}</p>
              <button type="button" class="btn min-h-12 border-[1.5px] border-moss px-5 py-1" data-turn="-1">Previous</button>
              <button type="button" class="btn min-h-12 bg-olive px-7 py-1 text-white" data-turn="1">Next</button>
            </div>
            <p class="mt-4 leading-snug max-sm:min-h-[10rem] sm:text-base lg:min-h-[4.5em] lg:text-lg" aria-live="polite"><span class="font-bold max-sm:mb-2 max-sm:block max-sm:border-l-[.4rem] max-sm:pl-3 max-sm:font-display max-sm:text-[2.6rem] max-sm:leading-[.9] max-sm:font-extrabold" style="border-color:var(--color-{VAR[f0[2]]})" id="who">{f0[1]}.</span> <span id="line">Selected for the {f0[2]}, {f0[3]}, at the ISSB of {f0[4]}.</span> <span id="college">{f0[5]}.</span></p>
          </div>
        </div>
        <div class="max-sm:hidden">
          <ul id="picks">{picks}
          </ul>
          <ul class="mt-8 flex flex-wrap gap-x-7 gap-y-2 text-base">
            <li class="flex items-center gap-2"><span class="size-4 bg-army"></span>Army</li><li class="flex items-center gap-2"><span class="size-4 bg-navy"></span>Navy</li><li class="flex items-center gap-2"><span class="size-4 bg-air"></span>Air Force</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="bg-plaster">
    <div class="wrap grid items-end gap-x-6 gap-y-8 py-14 sm:py-20 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:py-28">
      <div class="max-lg:order-2">{pic("greencard-a","Siraj Sir on the academy sofa with five green card holders of the 97 BMA batch",1600,1306,"w-full")}</div>
      <div class="max-lg:contents">
        <div class="lg:pb-12">
          <h2 class="text-[clamp(2.7rem,4.6vw,4.8rem)]">A second home for officers since 1 January 1989</h2>
          <p class="mt-6 max-w-[34rem]">More than 5,000 people have earned their green card from here, for long and short courses in the Army, the Navy and the Air Force. We think of the academy as a family, built on values, dedication and lifelong bonds.</p>
        </div>
        <div class="max-lg:order-3 max-lg:-mt-4">{pic("greencard-b","Siraj Sir with four more green card holders",1400,1143,"w-full")}</div>
      </div>
      <p class="order-4 -mt-6 text-base lg:col-span-2 lg:-mt-6">97 BMA green card holders with Siraj Sir</p>
    </div>
  </section>

  <section id="timetable" class="wrap py-14 sm:py-20 lg:py-36">
    <div class="grid gap-x-16 gap-y-4 lg:gap-y-6 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:items-end">
      <h2 class="h-section">Build your week</h2>
      <p class="max-w-[34rem]">Choose a class and see where it falls. When it looks right, send it to us on WhatsApp and we will reply with the current fee and your start date.</p>
    </div>
    <form id="form" class="mt-7 grid gap-y-7 sm:mt-10 lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:grid-rows-[auto_1fr] lg:gap-x-16">
      <div class="space-y-5 sm:space-y-7">
        <fieldset><legend class="mb-2 font-bold">I am preparing for</legend><div class="grid grid-cols-2 gap-2">{radio("exam","ISSB","ISSB",True)}{radio("exam","Preliminary","Preliminary written and viva")}</div></fieldset>
        <fieldset><legend class="mb-2 font-bold">I want to join the</legend><div class="grid grid-cols-3 gap-2">{radio("force","Army","Army",True)}{radio("force","Navy","Navy")}{radio("force","Air Force","Air Force")}</div></fieldset>
        <div id="issb-only" class="space-y-5 sm:space-y-7">
          <fieldset><legend class="mb-2 font-bold">Days</legend><div class="grid grid-cols-2 gap-2">{radio("days","Sat, Mon, Wed","Sat, Mon, Wed",True)}{radio("days","Sun, Tue, Thu","Sun, Tue, Thu")}</div></fieldset>
          <fieldset><legend class="mb-2 font-bold">Time</legend><div class="grid grid-cols-2 gap-2">{radio("time","8:30 to 11:00 AM","8:30 to 11 AM",True)}{radio("time","11:00 AM to 1:30 PM","11 AM to 1:30 PM")}{radio("time","1:30 to 4:00 PM","1:30 to 4 PM")}{radio("time","4:00 to 6:30 PM","4 to 6:30 PM")}</div></fieldset>
        </div>
        <p id="prelim-only" hidden>Preliminary classes run on Friday, Saturday and Sunday. We will confirm the hour when you write to us.</p>
      </div>
      <div class="self-start bg-olive px-5 py-5 text-white max-sm:-mx-5 sm:p-6 lg:col-start-2 lg:row-span-2 lg:row-start-1">
        <div class="grid grid-cols-[2.7rem_repeat(7,minmax(0,1fr))] sm:grid-cols-[4rem_repeat(7,minmax(0,1fr))]">
          <span></span>{"".join(f'<span class="pb-3 text-center text-base font-bold max-sm:text-sm">{d}</span>' for d in ["Sat","Sun","Mon","Tue","Wed","Thu","Fri"])}
          <div class="week relative text-sm text-plaster max-sm:text-xs" style="background-image:none" aria-hidden="true">{"".join(f'<span class="absolute -translate-y-1/2" style="top:calc(var(--h)*{h-7})">{(h-1)%12+1} {"AM" if h<12 else "PM"}</span>' for h in range(7,20,2))}</div>
          <div class="week relative col-span-7 grid grid-cols-7" id="week" aria-hidden="true"></div>
        </div>
        <p id="summary" class="mt-4 leading-snug sm:mt-5 sm:text-lg" aria-live="polite"></p>
        <ul class="mt-4 flex flex-wrap gap-x-6 gap-y-1 text-base text-plaster">
          <li class="flex items-center gap-2"><span class="size-4 bg-trophy"></span>Your class</li><li class="flex items-center gap-2"><span class="size-4 bg-moss"></span>Field exercise, Dhanmondi Lake</li><li class="flex items-center gap-2" id="key-special"><span class="size-4 border-2 border-dashed border-plaster"></span>Friday special class</li>
        </ul>
      </div>
      <div class="space-y-5 lg:col-start-1">
        <div><label for="name" class="mb-2 block font-bold">Your name</label><input id="name" name="name" autocomplete="name" class="block h-13 w-full border-[1.5px] border-moss bg-white px-4"></div>
        <button class="btn w-full bg-trophy text-ink hover:bg-olive hover:text-white">Send on WhatsApp</button>
        <p class="text-base text-moss">WhatsApp opens with the message written. Nothing is sent until you press send there.</p>
      </div>
    </form>
  </section>

  <section id="visit" class="bg-olive text-white">
    <div class="wrap grid gap-x-16 gap-y-10 py-14 sm:py-20 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:py-32">
      <div>
        <h2 class="h-section">Come up to the second floor</h2>
        <address class="mt-5 text-[1.3rem] leading-snug not-italic sm:mt-8 sm:text-2xl">64 Ga, Gha, Uma, West Tejturi Bazar<br>Farmgate, Dhaka 1215</address>
        <p class="mt-5 max-w-[34rem] text-plaster">Look for the building opposite Jahanara Garden, beside the University of Asia Pacific.</p>
        <p lang="bn" class="mt-3 max-w-[34rem] text-plaster">৬৪ গ, ঘ, ঙ পশ্চিম তেজতুরী বাজার (মৃধা মহল, ৩য় তলা), প্যারাগনের বিপরীতে, ফার্মগেট</p>
        <a href="{MAP}" target="_blank" rel="noopener" class="btn mt-6 border-2 border-plaster max-sm:w-full hover:bg-white hover:text-ink">Open in Google Maps</a>
      </div>
      <div class="self-end">
        <a href="tel:{TEL}" class="block font-display text-[clamp(3.6rem,6.6vw,6.4rem)] leading-none font-extrabold whitespace-nowrap text-trophy hover:text-white">{PHONE}</a>
        <p class="mt-4 text-xl">Open every day, 8 AM to 8 PM</p>
        <ul class="mt-4 grid grid-cols-2 gap-x-6 sm:block">
          <li><a class="link inline-block py-2.5 sm:py-1.5" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li>
          <li class="col-span-2 max-sm:order-last"><a class="link inline-block py-2.5 sm:py-1.5" href="mailto:sirajacademy89@gmail.com">sirajacademy89@gmail.com</a></li>
          <li><a class="link inline-block py-2.5 sm:py-1.5" href="{FB}" target="_blank" rel="noopener">Facebook</a></li>
          <li><a class="link inline-block py-2.5 sm:py-1.5" href="{IG}" target="_blank" rel="noopener">Instagram</a></li>
        </ul>
      </div>
    </div>
  </section>
</main>
<footer class="bg-olive-deep text-plaster"><div class="wrap flex flex-wrap justify-between gap-x-10 gap-y-1 py-6 text-base"><p>Siraj Academy, first defence academy of Bangladesh</p><p>We care and achieve maximum</p></div></footer>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''
Path(__file__).with_name("index.html").write_text(page, encoding="utf-8")
