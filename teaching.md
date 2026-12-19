---
layout: page
title: Teaching
subtitle: Courses and lab materials from LaCASA
permalink: /teaching/
---

<style>
  .course-card { height: 100%; display: flex; flex-direction: column; border-radius: 10px; overflow: hidden; }
  .course-card .card-image img { width: 100%; aspect-ratio: 9 / 5; object-fit: cover; display: block; }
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
        <img src="{{ '/assets/teaching/embedded-card.jpg' | relative_url }}" alt="MSP430F5529 LaunchPad board">
      </div>
      <div class="card-content">
        <p class="course-name">Embedded Systems</p>
        <p>Programming the MSP430 microcontroller in C and assembly: lectures from CPE 323 and lab
        tutorials from CPE 325.</p>
        <div class="buttons">
          <a class="button course-btn" href="{{ '/teaching/cpe323/' | relative_url }}">CPE 323 lectures</a>
          <a class="button course-btn" href="{{ '/teaching/cpe325/' | relative_url }}">CPE 325 labs</a>
        </div>
      </div>
    </div>
  </div>

  <div class="column is-4">
    <div class="course-placeholder">More courses coming soon</div>
  </div>

  <div class="column is-4">
    <div class="course-placeholder">More courses coming soon</div>
  </div>

</div>
