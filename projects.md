---
layout: page
title: Projects
subtitle: Research and design work from the lab
permalink: /projects/
---

<style>
  .course-card { height: 100%; display: flex; flex-direction: column; border-radius: 10px; overflow: hidden; }
  .course-card .card-image img { width: 100%; aspect-ratio: 9 / 5; object-fit: cover; display: block; background: #000; }
  .course-card .card-content { flex: 1; }
  .course-card .course-name { font-size: 1.3rem; font-weight: 600; margin-bottom: .2rem; }
  .course-card .proj-meta { color: #178dab; font-weight: 500; margin-bottom: .1rem; }
  .course-card .proj-courses { color: #777; font-size: .9rem; margin-bottom: .7rem; }
  .course-card .buttons { margin-top: .75rem; }
  .course-btn { background: #178dab !important; color: #fff !important; border: none !important; }
  .course-placeholder { height: 100%; min-height: 320px; border: 2px dashed #cfd8dc; border-radius: 10px;
                        display: flex; align-items: center; justify-content: center; color: #9aa5ab;
                        font-size: 1.1rem; }
</style>

<div class="columns is-multiline">

{% for p in site.data.projects %}
  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/projects/' | append: p.image | relative_url }}" alt="{{ p.image_alt }}">
      </div>
      <div class="card-content">
        <p class="course-name">{{ p.title }}</p>
        <p class="proj-meta">{{ p.people }} · {{ p.when }}</p>
        {% if p.courses %}<p class="proj-courses">{{ p.courses }}</p>{% endif %}
        <p>{{ p.description }}</p>
        <div class="buttons">
          {% for l in p.links %}
          <a class="button course-btn" href="{{ l.url }}" target="_blank" rel="noopener">{{ l.label }}</a>
          {% endfor %}
        </div>
      </div>
    </div>
  </div>
{% endfor %}

  <div class="column is-4">
    <div class="course-placeholder">More projects coming soon</div>
  </div>

</div>
