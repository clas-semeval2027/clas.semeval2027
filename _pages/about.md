---
layout: about
title: home
permalink: /

subtitle:

profile:
  align: left
  image: # clas_logo.png
  image_circular: false

selected_papers: false
social: false

announcements:
  enabled: false
  scrollable: true
  limit: 5

latest_posts:
  enabled: false
  scrollable: true
  limit: 3
---

We are happy to announce the **CLaS: Cross-Lingual Alignment and Steering of Large Language Models** Shared Task at *SemEval 2027*.

The CLaS shared task focuses on controlling the output language of large language models (LLMs) through **inference-time internal interventions**. Given a question in a source language, participants steer a model to generate a relevant and coherent answer in a specified target language.

We encourage participants to develop new approaches to language steering, improve existing methods, and combine complementary techniques. We are particularly interested in methods that achieve reliable language control while preserving the relevance and quality of model responses.

The task also provides an opportunity to investigate how language information is represented within multilingual LLMs and whether steering methods generalize across languages, including low-resource languages.

### Participate in CLaS

We welcome researchers and teams interested in participating in the CLaS Shared Task at SemEval 2027.

<div class="task-buttons" style="margin: 0;">
  <a href="{{ '/register/' | relative_url }}" class="btn btn--primary">Register your team</a>
  <span class="btn" aria-disabled="true" style="opacity: 0.55; cursor: not-allowed;">Submissions open January 10, 2027</span>
</div>
<div style="height: 16px;"></div>

Registration is now available through our website. System submissions will open on January 10, 2027, at the beginning of the evaluation period. See the [submission instructions]({{ '/submit/' | relative_url }}) for how to prepare your code.

### Resources

- **[Task description]({{ '/task/' | relative_url }}):** Tracks, models, permitted methods, and evaluation.
- **[Submission]({{ '/submit/' | relative_url }}):** How to submit your system, with a checklist.
- **[Important dates]({{ '/dates/' | relative_url }}):** Evaluation and publication timeline.
- **[GitHub repository](https://github.com/d-gurgurov/CLaS-SemEval-2027):** Code for obtaining training and validation data, running baseline generations, and evaluating results.