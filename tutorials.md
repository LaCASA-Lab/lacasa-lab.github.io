---
layout: page
title: Tutorials
subtitle: Guides and how-tos from the lab
permalink: /tutorials/
---

<style>
  .course-card { height: 100%; display: flex; flex-direction: column; border-radius: 10px; overflow: hidden; }
  .course-card .card-image img { width: 100%; aspect-ratio: 9 / 5; object-fit: cover; display: block; }
  .course-card .card-text-image { width: 100%; aspect-ratio: 9 / 5; background: #178dab; color: #fff;
                                  display: flex; flex-direction: column; align-items: center; justify-content: center;
                                  font-size: 2rem; font-weight: 600; }
  .course-card .card-text-image span { font-size: 1rem; font-weight: 400; opacity: .85; }
  .course-card .card-content { flex: 1; }
  .course-card .course-name { font-size: 1.3rem; font-weight: 600; margin-bottom: .35rem; }
  .course-card .buttons { margin-top: .75rem; }
  .course-btn { background: #178dab !important; color: #fff !important; border: none !important; }
  .course-placeholder { height: 100%; min-height: 320px; border: 2px dashed #cfd8dc; border-radius: 10px;
                        display: flex; align-items: center; justify-content: center; color: #9aa5ab;
                        font-size: 1.1rem; }
</style>

<div class="columns is-multiline">

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/kicad-card.jpg' | relative_url }}" alt="Finished 555-timer LED flasher PCB">
      </div>
      <div class="card-content">
        <p class="course-name">Designing Your First PCB Using KiCad</p>
        <p>Build a 555-timer LED flasher on a breadboard, then design, order, and solder your own
        two-layer PCB.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/tutorials/kicad-pcb/' | relative_url }}">Open tutorial</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="card course-card">
      <div class="card-image">
        <img src="{{ '/assets/tutorials/intel-vtune-card.jpg' | relative_url }}" alt="Example hotspots chart showing CPU time per function">
      </div>
      <div class="card-content">
        <p class="course-name">Intel VTune Tutorial</p>
        <p>Find performance bottlenecks in your programs with the Intel VTune Profiler.</p>
        <div class="buttons">
          <a class="button course-btn" href="https://github.com/uah-lacasa/vtune_tutorial">View on GitHub</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="course-placeholder">More tutorials coming soon</div>
  </div>

</div>
