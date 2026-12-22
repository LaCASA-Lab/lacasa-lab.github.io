---
layout: page
title: "CPE 325: Student Projects"
subtitle: "Final projects built by students<br>on the MSP430F5529 LaunchPad"
permalink: /teaching/cpe325-projects/
---

<style>
  .wide { position: relative; width: 96vw; max-width: 1150px; left: 50%; transform: translateX(-50%); }
  .proj { display: flex; gap: 2rem; align-items: flex-start; padding: 1.5rem;
          border: 1px solid #e3e3e3; border-radius: 10px; margin-bottom: 1.5rem; background: #fff; }
  .proj-video { width: 300px; flex-shrink: 0; }
  .proj-video video { width: 100%; aspect-ratio: 9 / 16; border-radius: 8px; background: #000; display: block; }
  .proj-title { font-size: 1.5rem; font-weight: 600; color: #222; margin-bottom: .2rem; }
  .proj-meta { color: #178dab; font-weight: 500; margin-bottom: .9rem; }
  .proj-desc { color: #444; line-height: 1.65; margin-bottom: 1rem; }
  .proj-tags { display: flex; flex-wrap: wrap; gap: .4rem; margin-bottom: 1rem; }
  .proj-tag { background: #e3f4f8; color: #0f6f87; font-size: .85rem; padding: .2rem .6rem; border-radius: 6px; }
  .proj-label { font-size: .9rem; font-weight: 600; color: #555; margin-bottom: .4rem; }
  .proj-credit { font-size: .85rem; color: #888; margin-top: .8rem; }
  .proj-credit a { color: #178dab; }
  @media (max-width: 760px) {
    .proj { flex-direction: column; align-items: center; }
    .proj-video { width: 100%; max-width: 320px; }
  }
</style>

<div class="wide">

<p class="mb-5">Every semester, students in <a href="{{ '/teaching/cpe325/' | relative_url }}">CPE 325: Embedded Systems Laboratory</a>
finish the course with a project of their own design, combining the MSP430 peripherals they learned in the labs
with external hardware. Here are some of them.</p>

{% assign folder = '/assets/projects/cpe325/' %}
{% for p in site.data.cpe325_projects %}
  <div class="proj">
    <div class="proj-video">
      <video controls preload="none" playsinline
             poster="{{ folder | append: p.poster | relative_url }}">
        <source src="{{ folder | append: p.video | relative_url }}" type="video/mp4">
        Your browser can't play this video. <a href="{{ folder | append: p.video | relative_url }}">Download it</a> instead.
      </video>
    </div>
    <div>
      <p class="proj-title">{{ p.title }}</p>
      <p class="proj-meta">{{ p.student }} · {{ p.semester }}</p>
      <p class="proj-desc">{{ p.description }}</p>
      <p class="proj-label">What they used from the course</p>
      <div class="proj-tags">{% for t in p.topics %}<span class="proj-tag">{{ t }}</span>{% endfor %}</div>
      {% if p.credit %}<p class="proj-credit">{{ p.credit }}</p>{% endif %}
    </div>
  </div>
{% endfor %}

</div>
