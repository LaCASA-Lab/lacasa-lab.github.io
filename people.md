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
