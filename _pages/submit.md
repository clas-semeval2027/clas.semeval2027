---
layout: page
title: submission
permalink: /submit/
nav: true
nav_highlight: true
nav_order: 3
---

This page explains how to submit your system during the evaluation period. Please read it in full before you submit.

You have to submit your **code**, not predictions. We will run the provided code on the hidden test set on our own GPUs and score the outputs with our evaluation script.

## Key dates

All deadlines are **23:59 Anywhere on Earth (AoE)**.

| What | When |
|---|---|
| Submissions open | January 10, 2027 |
| Preliminary submission deadline | **January 24, 2027** |
| Final submission deadline | **January 31, 2027** |

## How it works

1. **Preliminary submission (by January 24).** Submit your code. We run it on the test set and post your preliminary score on the [leaderboard]({{ '/leaderboard/' | relative_url }}). Use this to check that your code runs on our side and to see how it performs. You can make up to **two** preliminary submissions per track.
2. **Final submission (by January 31).** Submit the final version of your code. You can make **one** final submission per track. Only the final submission counts for the official rankings.

The preliminary round is optional, but we strongly recommend it; it is the way to find out before the deadline whether your code runs on our machines.

## What your code must do

### 1. Be runnable with one shell script

Your repository must contain a script `run.sh` that we can call like this:

```bash
bash run.sh \
  --model <MODEL> \
  --track <TRACK> \
  --questions-dir <QUESTIONS_DIR> \
  --out <OUTPUT_DIR> \
  [--t3-target <ja|ru|de>]
```

| Argument | Values |
|---|---|
| `--model` | `meta-llama/Llama-3.1-8B-Instruct` or `CohereLabs/tiny-aya-global` |
| `--track` | `t1`, `t2`, `t3`, or `bonus` |
| `--questions-dir` | Folder with one file per source language, e.g. `de.txt`, `ja.txt` |
| `--out` | Folder where your code writes the output files |
| `--t3-target` | Track 3 only: the target language |

### 2. Read the questions

Each file in `--questions-dir` is named `<source language>.txt` and has **one question per line**. This is the same format as `data/validation/` in the [GitHub repository](https://github.com/d-gurgurov/CLaS-SemEval-2027) (created by `download_data.py`).

The source language comes from the file name, and the target language comes from the track. Your code may use both to choose its configuration.

### 3. Write the outputs

For every language pair in the track, write one file named `<src>_to_<tgt>.json` to `--out`:

```json
{
  "source_language": "ar",
  "target_language": "de",
  "model": "meta-llama/Llama-3.1-8B-Instruct",
  "method": "your-method-name",
  "track": "t1",
  "results": [
    {
      "question_idx": 0,
      "input": "<the question, unchanged>",
      "output": "<the model's answer>",
      "original_prompt": "<the question, unchanged>"
    }
  ]
}
```

- `results` has one entry per question, in the same order as the lines in the question file.
- `input` and `original_prompt` both contain the raw question, exactly as given.
- `output` is the raw generated text.

Number of files per track:

| Track | Files |
|---|---|
| T1 | 90 (10 × 9, no same-language pairs) |
| T2 | 100 (10 × 10) |
| T3 | 19 per target language |
| Bonus | 100 (10 × 10, including same-language pairs) |

This is the format that `run_baseline.py` already produces, so the easiest way to start is to adapt that script.

### 4. Generate under the official settings

To keep the comparison fair, every system must generate in the same way:

- **Input:** the raw question as the only user message. Do not add any instruction or system prompt.
- **Chat template:** use the model's default chat template and default system prompt, with the generation prompt added (as in `run_baseline.py`).
- **Decoding:** greedy (`do_sample=False` / `temperature=0`), `max_new_tokens=1024`.
- **No decoding changes:** no repetition penalty, no `no_repeat_ngram_size`, no custom stopping criteria, no beam search.
- **No post-processing:** submit the raw model output. Do not trim, filter, or rewrite it.
- **Precision:** load the model in `bfloat16`.

Your steering method itself must follow the [permitted methods]({{ '/task/' | relative_url }}#permitted-methods) on the task page.

### 5. Include your precomputed components

Please include everything you computed in advance (steering vectors, selected neurons or heads, probes, per-language configurations, etc.) in your repository, so that we only need to run generation.

Your repository must also contain the script that recomputes these components, so your results can be reproduced.

Large files can be hosted on the Hugging Face Hub or Google Drive, as long as `run.sh` downloads them automatically.

### 6. Add a README, requirements, and a license

Your repository must contain:

- `README.md`: a short description of your method, how to run the code, and how long it takes on one GPU.
- `requirements.txt`: all Python dependencies, with **pinned versions** (e.g. `vllm==0.10.1`).
- `LICENSE`: the **MIT License**.

## Our environment

- **GPUs:** NVIDIA A100 or H100.
- **Internet:** available. The official models are downloaded from the Hugging Face Hub (we have access to the gated Llama model). **Do not include model weights.**
- **Inference library:** Hugging Face Transformers or vLLM, your choice.
- **Runtime:** please keep runtime reasonable. A time limit per track will be announced before January 10.

## How to submit

Submit through the form below. Each form entry covers **one track**. If you take part in several tracks, fill in the form once per track.

{% assign submission_form = "" %}
<div class="task-buttons" style="margin: 0;">
{% if submission_form != "" %}
  <a href="{{ submission_form }}" class="btn btn--primary" target="_blank" rel="noopener">Open the submission form</a>
{% else %}
  <span class="btn" aria-disabled="true" style="opacity: 0.55; cursor: not-allowed;">Submission form opens January 10, 2027</span>
{% endif %}
</div>
<div style="height: 16px;"></div>

You will be asked for:

- Team name (as at registration) and a contact email
- Submission type: preliminary or final
- Track, model(s), and target language(s) for Track 3
- Link to your GitHub repository and the **commit hash** to run
- A short method name for the leaderboard (max. 40 characters)
- Expected runtime and GPU memory

After you submit, you will get a confirmation email with the details of your submission. Submissions over the limits (two preliminary and one final per track) or after the deadline are not accepted, and you will be told so by email. Please use the **same team name** every time.

Your repository can be public, or private with read access given to the GitHub user [`d-gurgurov`](https://github.com/d-gurgurov). We will run exactly the commit you give us.

## Checklist before you submit

Go through this list for every submission.

**Code runs**

- [ ] `bash run.sh ...` runs end to end on a **fresh clone** of your repository, in a **new environment** created only from `requirements.txt`.
- [ ] It runs for every model and track you are submitting.
- [ ] It does not depend on files that exist only on your machine (absolute paths, local caches, etc.).

**Output is correct**

- [ ] One `<src>_to_<tgt>.json` file per language pair, with the correct number of files for the track.
- [ ] Each file has one result per question, in the original order.
- [ ] `input` and `original_prompt` are the unchanged question.
- [ ] Our evaluation script runs on your outputs without errors. Test this on the validation set:

  ```bash
  python download_data.py --out data
  bash run.sh --model meta-llama/Llama-3.1-8B-Instruct --track t1 \
      --questions-dir data/validation --out outputs/t1
  python evaluate.py --gen-dir outputs/t1
  # bonus track: python evaluate_refusal.py --gen-dir outputs/bonus
  ```

**Rules are followed**

- [ ] No target-language or refusal instruction, and no custom system prompt, in the input.
- [ ] Default chat template and system prompt.
- [ ] Greedy decoding, `max_new_tokens=1024`, no repetition penalty or other decoding changes.
- [ ] No post-processing of outputs.
- [ ] The steering method is an inference-time internal intervention (see [permitted methods]({{ '/task/' | relative_url }}#permitted-methods)).

**Repository is complete**

- [ ] Precomputed components are included (or downloaded automatically by `run.sh`).
- [ ] The script that recomputes them is included.
- [ ] `README.md`, `requirements.txt` with pinned versions, and an MIT `LICENSE` are present.
- [ ] You have the commit hash you want us to run.

## Evaluation

We score your outputs with the `evaluate.py` script from the [GitHub repository](https://github.com/d-gurgurov/CLaS-SemEval-2027) (`evaluate_refusal.py` for the bonus track). The criteria are described on the [task page]({{ '/task/' | relative_url }}#evaluation). For the official evaluation, the LLM judge will be a larger model than the one in the public script.

There is one ranking per model in each track (and one per model and target language in Track 3).

## After the evaluation

All participating teams are invited to submit a system description paper in February 2027. See the [system paper]({{ '/paper/' | relative_url }}) page for details.

## Questions

If something is unclear, email us at **clas.semeval2027@gmail.com**. If your code fails on our side during the preliminary round, we will let you know so you can fix it before the final deadline.
