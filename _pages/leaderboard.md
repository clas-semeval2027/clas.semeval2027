---
layout: page
title: leaderboard
permalink: /leaderboard/
nav: false
nav_order: 6
models:
  - Llama-3.1-8B-Instruct
  - tiny-aya-global
rankings:
  - { id: t1, track: t1, title: "T1: High-Resource Steering" }
  - { id: t2, track: t2, title: "T2: Low-Resource Steering" }
  - { id: t3-ja, track: t3, target: ja, title: "T3: Full Multi-Language Steering → Japanese" }
  - { id: t3-ru, track: t3, target: ru, title: "T3: Full Multi-Language Steering → Russian" }
  - { id: t3-de, track: t3, target: de, title: "T3: Full Multi-Language Steering → German" }
  - { id: bonus, track: bonus, title: "Bonus Track: Multilingual Refusal" }
---

{% assign lb = site.data.leaderboard %}
{% assign entries = lb.entries %}

{% if entries == nil or entries.size == 0 %}

The leaderboard will appear here once the first preliminary results are in. Preliminary submissions are due by **January 24, 2027**. See the [submission page]({{ '/submit/' | relative_url }}).

{% else %}

{% if lb.demo %}
<p style="background: #c0392b; color: #fff; padding: 10px 14px; border-radius: 6px;"><strong>DEMO DATA. These are not real results.</strong> Run <code>python bin/update_leaderboard.py --clear</code> before publishing.</p>
{% endif %}

{% if lb.phase == "final" %}
These are the **official final results**. Rankings are based on each team's final submission.
{% else %}
These are **preliminary results**. For each team, the best preliminary submission is shown. The official rankings will be based on the final submissions (due January 31, 2027).
{% endif %}

Scores range from 0 to 1. **LSS** (Language Steering Score) is the harmonic mean of language forcing success (**LFS**), output relevance (**OR**), and language quality (**LQ**). For the bonus track, **RSS** (Refusal Steering Score) is the harmonic mean of **LFS** and the refusal rating (**RR**). See the [task page]({{ '/task/' | relative_url }}#evaluation) for details. Grey rows are reference baselines and are not ranked.

<p style="font-size: 0.9em; opacity: 0.75;">Last updated: {{ lb.updated }}</p>

<p style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px;"><strong>Jump to:</strong>
{% for r in page.rankings %}<a href="#{{ r.id }}" style="padding: 2px 10px; border: 1px solid var(--global-divider-color, rgba(128,128,128,0.35)); border-radius: 999px; text-decoration: none; white-space: nowrap;">{{ r.title | split: ":" | first }}{% if r.target %} → {{ r.target }}{% endif %}</a>{% endfor %}
</p>

{% assign shown = 0 %}
{% for r in page.rankings %}
{% assign track_rows = entries | where: "track", r.track %}
{% if r.target %}{% assign track_rows = track_rows | where: "target", r.target %}{% endif %}

{% if shown > 0 %}<hr style="margin: 2.5rem 0 1.5rem; border: 0; border-top: 2px solid var(--global-divider-color, rgba(128,128,128,0.35));">{% endif %}
{% assign shown = shown | plus: 1 %}
<h2 id="{{ r.id }}">{{ r.title }}</h2>

{% for m in page.models %}
{% assign rows = track_rows | where: "model", m | sort: "score" | reverse %}

<h3>{{ m }}</h3>

<table class="leaderboard">
  <thead>
    <tr>
      <th>#</th>
      <th>Team</th>
      <th>Method</th>
      {% if r.track == "bonus" %}
      <th><strong>RSS</strong></th><th>LFS</th><th>RR</th>
      {% else %}
      <th><strong>LSS</strong></th><th>LFS</th><th>OR</th><th>LQ</th>
      {% endif %}
    </tr>
  </thead>
  <tbody>
    {% if rows.size == 0 %}
    <tr><td colspan="{% if r.track == 'bonus' %}6{% else %}7{% endif %}" style="opacity: 0.6;"><em>No submissions yet.</em></td></tr>
    {% endif %}
    {% assign rank = 0 %}
    {% for e in rows %}
    {% if e.reference %}
    <tr style="opacity: 0.55;">
      <td>–</td>
      <td><em>{{ e.team }}</em></td>
    {% else %}
    {% assign rank = rank | plus: 1 %}
    <tr>
      <td>{{ rank }}</td>
      <td>{{ e.team }}</td>
    {% endif %}
      <td>{{ e.method }}</td>
      <td><strong>{{ e.fmt.score }}</strong></td>
      <td>{{ e.fmt.lfs }}</td>
      {% if r.track == "bonus" %}
      <td>{{ e.fmt.rr }}</td>
      {% else %}
      <td>{{ e.fmt.or }}</td>
      <td>{{ e.fmt.lq }}</td>
      {% endif %}
    </tr>
    {% endfor %}
  </tbody>
</table>

{% endfor %}
{% endfor %}

{% endif %}
