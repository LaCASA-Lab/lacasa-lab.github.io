---
layout: page
title: People
subtitle: The LaCASA team
permalink: /people/
---

<style>
  .people-group { font-size: 1.4rem; font-weight: 600; color: #0f6f87; border-left: 4px solid #178dab;
                  padding-left: .7rem; margin: 2rem 0 1rem; border-radius: 0; }
  .people-group:first-of-type { margin-top: 0; }
  .person { display: flex; gap: 1.75rem; align-items: flex-start; padding: 1.5rem;
            border: 1px solid #e3e3e3; border-radius: 10px; margin-bottom: 1rem; background: #fff; }
  .person-photo { width: 160px; height: 160px; flex-shrink: 0; border-radius: 50%;
                  object-fit: cover; border: 3px solid #e3f4f8; }
  .person-initials { width: 160px; height: 160px; flex-shrink: 0; border-radius: 50%;
                     background: #e3f4f8; color: #0f6f87; font-size: 2.6rem; font-weight: 700;
                     display: flex; align-items: center; justify-content: center; }
  .person-name { font-size: 1.4rem; font-weight: 600; color: #222; margin-bottom: .1rem; }
  .person-title { color: #178dab; font-weight: 500; margin-bottom: .6rem; }
  .person-degrees { margin: 0 0 .7rem 1.2rem; font-size: .95rem; }
  .person-bio { color: #444; line-height: 1.6; }
  .person-bio p { margin-bottom: .8rem; }
  .person-bio a { color: #178dab; }
  .person-contact { margin-top: .6rem; padding: .8rem 1rem; background: #f3fafc; border-left: 4px solid #178dab;
                    border-radius: 0; font-size: .92rem; line-height: 1.6; color: #444; }
  @media (max-width: 700px) {
    .person { flex-direction: column; align-items: center; text-align: center; }
    .person-degrees { list-style: none; margin-left: 0; }
  }
  .alumni-sub { font-size: 1.15rem; font-weight: 600; color: #333; margin: 1.5rem 0 .6rem; }
  .alumni-list { list-style: none; margin: 0 !important; padding: 0; }
  .alumni-list > li { padding: .75rem 0; border-bottom: 1px solid #eee; margin: 0 !important; }
  .alumni-name { font-weight: 600; color: #222; }
  .alumni-meta { color: #555; }
  .alumni-works { margin: .35rem 0 0 1.2rem !important; font-size: .95rem; }
  .alumni-works li { margin: .15rem 0 !important; }
  .alumni-works a { color: #178dab; }
  .alumni-type { color: #777; }
  .ug-list { columns: 2; column-gap: 2.5rem; }
  .ug-list > li { break-inside: avoid; }
  @media (max-width: 700px) { .ug-list { columns: 1; } }
</style>

{% for g in site.data.people %}
<h2 class="people-group">{{ g.group }}</h2>

{% for p in g.people %}
  {% assign photo_path = '/assets/people/' | append: p.photo %}
  {% assign found = site.static_files | where: "path", photo_path | first %}
  <div class="person">
    {% if found %}
      <img class="person-photo" src="{{ photo_path | relative_url }}" alt="Photo of {{ p.name }}">
    {% else %}
      <div class="person-initials" aria-hidden="true">{{ p.initials }}</div>
    {% endif %}
    <div>
      <p class="person-name">{{ p.name }}</p>
      <p class="person-title">{{ p.title }}</p>
      {% if p.degrees %}
      <ul class="person-degrees">
        {% for d in p.degrees %}<li>{{ d }}</li>{% endfor %}
      </ul>
      {% endif %}
      {% if p.bio %}<div class="person-bio">{{ p.bio | markdownify }}</div>{% endif %}
      {% if p.contact or p.email %}
      <div class="person-contact">
        <strong>Contact</strong><br>
        {% for c in p.contact %}{{ c }}<br>{% endfor %}
        {% if p.email %}Email: <a href="mailto:{{ p.email }}">{{ p.email }}</a>{% endif %}
      </div>
      {% endif %}
    </div>
  </div>
{% endfor %}
{% endfor %}

<h2 class="people-group">Alumni</h2>

<p class="alumni-sub">Graduated Ph.D. and Master's Students</p>
<ul class="alumni-list">
{% for a in site.data.alumni.graduate %}
  <li>
    <span class="alumni-name">{{ a.name }}</span>
    <span class="alumni-meta"> · {{ a.degree }}{% if a.notes %} · {{ a.notes }}{% endif %}</span>
    {% if a.works %}
    <ul class="alumni-works">
      {% for w in a.works %}
      <li><span class="alumni-type">{{ w.type }}:</span>
        {% if w.file %}<a href="{{ '/assets/alumni/' | append: w.file | relative_url }}" target="_blank" rel="noopener">{{ w.title }}</a> (PDF)
        {% elsif w.url %}<a href="{{ w.url }}" target="_blank" rel="noopener">{{ w.title }}</a>
        {% else %}{{ w.title }}{% endif %}
      </li>
      {% endfor %}
    </ul>
    {% endif %}
  </li>
{% endfor %}
</ul>

<p class="alumni-sub">Graduated Undergraduate Researchers</p>
<ul class="alumni-list ug-list">
{% for a in site.data.alumni.undergraduate %}
  <li>
    <span class="alumni-name">{{ a.name }}</span>
    <span class="alumni-meta"> · {{ a.degree }}{% if a.notes %} · {{ a.notes }}{% endif %}</span>
  </li>
{% endfor %}
</ul>
