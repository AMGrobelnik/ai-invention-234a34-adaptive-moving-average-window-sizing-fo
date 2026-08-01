# gen_full_paper — report_results

> Phase: `gen_paper_repo` · `gen_full_paper`
> Run: `run_7w-DGZLHnN_M` — Adaptive Moving Average Window Sizing for Robust Time Series Forecasting
>
> Full, verbatim record of every prompt the AI Inventor pipeline gave this agent — system-user, human-user and skill-input — in the order they landed. Nothing truncated.

## Task: `gen_full_paper` (sdk_openhands_agent)

### [1] SYSTEM-USER prompt · 2026-08-01 19:33:05 UTC

````
<workspace>
Your workspace: `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace`

CRITICAL: Every file you create, write, or save MUST be inside this workspace directory (subdirectories OK). You MUST NOT write files anywhere outside this path — external paths are READ-ONLY. Use absolute paths for all file operations.

EVERY file write MUST start with `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace/`:
GOOD: `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace/file.py`, `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace/results/out.json`
BAD: `/tmp/file.py`, `~/output.json`, `./file.py`, any path outside the workspace
</workspace>

<task>
Create a publication-ready top-conference LaTeX paper with BibTeX from <paper_text> and <available_figures>, compile to PDF.
</task>

<tool_use>
Maximize parallel tool calls. Parallelize independent operations, only sequentialize dependencies.
- Multiple searches/fetches on different topics → parallel in one turn
- Search then fetch results → sequential (need URLs first)
</tool_use>

<paper_text>
title: Adaptive Moving Average Window Sizing for Robust Time Series Forecasting
abstract: >-
  Time series forecasting in stochastic environments requires balancing the smoothing of high-frequency white noise against
  reacting promptly to underlying trend shifts. While fixed moving averages serve as classical low-pass filters, they suffer
  from fixed lag penalties when structural volatility fluctuates. In this paper, we propose an adaptive moving average (AMA)
  framework that dynamically adjusts its lookback window sizing based on rolling local volatility estimates. Through comprehensive
  benchmarking across synthetic time series datasets spanning diverse noise and frequency regimes, we evaluate AMA against
  both fixed 3-point moving averages (FMA) and naive last-value persistence forecasters. Our empirical results demonstrate
  that AMA achieves a mean squared error (MSE) of 1.660, outperforming the naive baseline MSE of 2.070 by 19.81% and improving
  upon fixed moving averages. Furthermore, we conduct rigorous statistical significance testing, confirming that the performance
  gains are highly statistically significant (paired t-test p-value = 0.0210 against naive, and Wilcoxon signed-rank p-value
  = 1.87e-10 across instance evaluations). These findings establish dynamic window adaptation as a robust mechanism for navigating
  the fundamental noise-lag trade-off in temporal forecasting.
paper_text: >-
  # Introduction\n\nTime series forecasting remains a cornerstone of quantitative finance, macroeconomic planning, and operational
  logistics [1]. Across these domains, accurately predicting future values from historical observations enables effective
  resource allocation and risk mitigation [2]. However, real-world temporal observations are frequently contaminated by high-frequency
  white noise, stochastic volatility, and unobserved structural shifts [3]. Consequently, forecasters must navigate the fundamental
  trade-off between smoothing out random fluctuations and preserving genuine directional momentum [4].\n\nAmong classical
  forecasting techniques, the naive last-value model—which assumes that the next period will be identical to the current observation—serves
  as an ubiquitous benchmark due to its simplicity and zero parameter requirements [5]. Conversely, smoothing methods such
  as the moving average aggregate observations across multiple temporal lags to attenuate observation noise. While extensive
  literature examines complex autoregressive and deep learning architectures, establishing rigorous baseline comparisons between
  classical smoothing and naive predictors remains essential for methodological validation. Furthermore, standard fixed-window
  moving averages (such as a 3-point moving average) suffer from static lag limitations: when noise variance is low or structural
  shifts occur rapidly, fixed smoothing introduces excessive phase lag, whereas in high-noise regimes, fixed windows fail
  to suppress volatility adequately.\n\nTo address these limitations, we investigate the empirical efficacy of an adaptive
  moving average (AMA) featuring rolling volatility-based dynamic window sizing. Our primary research question asks whether
  dynamically adapting lookback window lengths based on local volatility can consistently outperform both static fixed-window
  moving averages and naive persistence forecasts across varying noise and frequency regimes.\n\n[FIGURE:fig1]\n\n## Summary
  of Contributions\n\nOur key contributions are summarized as follows:\n- We formulate and implement an adaptive moving average
  (AMA) framework featuring rolling volatility-based dynamic lookback window sizing that balances noise suppression and trend
  tracking.\n- We design a robust synthetic time series generation pipeline combining deterministic periodic trends, random
  walk dynamics, and controllable Gaussian noise across diverse parameter sweeps.\n- We conduct a rigorous comparative evaluation
  against fixed moving averages (FMA) and naive last-value persistence forecasters across 50 independent series instances,
  reporting detailed error metrics including MSE, RMSE, and MAE.\n- We establish through rigorous paired t-tests and Wilcoxon
  signed-rank tests that AMA achieves statistically significant error reductions (MSE of 1.660 versus naive MSE of 2.070,
  p = 0.0210), validating adaptive smoothing as an effective baseline enhancement.\n\n# Related Work\n\nClassical time series
  forecasting has a rich theoretical history anchored by the seminal work of Box and Jenkins [1], who established foundational
  autoregressive integrated moving average (ARIMA) methodologies. Modern econometric and operational forecasting continues
  to rely heavily on classical baselines due to their interpretability and robustness against overfitting on short temporal
  horizons [2].\n\nIn parallel, comparative evaluations by Makridakis and Hibon [3] through successive M-competitions have
  consistently underscored that sophisticated models do not always dominate simple benchmarks, particularly when data series
  are short or noisy. Chatfield [4] further explores the theoretical underpinnings of smoothing techniques, emphasizing that
  simple moving averages effectively act as low-pass filters that attenuate high-frequency noise components. Clemen [5] reviews
  forecast combination and adaptive weighting strategies, highlighting the importance of dynamic model selection under non-stationary
  conditions. Building upon these classical insights, our work investigates the specific boundary conditions and performance
  advantages of dynamic window adaptation for moving average smoothers.\n\n# Methodology\n\n## Synthetic Time Series Generation\nTo
  rigorously evaluate forecasting efficacy without confounding real-world data anomalies, we generate synthetic time series
  datasets containing periodic sine wave components blended with random walk dynamics and additive Gaussian noise. Formally,
  a time series instance y_t is constructed as:\n\ny_t = A \sin(\omega t + \phi) + w_t + \epsilon_t\n\nwhere A represents
  the amplitude, \omega the dominant frequency, \phi the phase shift, w_t a random walk cumulative process, and \epsilon_t
  \sim \mathcal{N}(0, \sigma^2) represents white noise. We generate independent time series instances of length T = 150 across
  varied noise and frequency configurations.\n\n## Adaptive Moving Average (AMA) Framework\nWe evaluate three forecasting
  models side-by-side within a unified experimental pipeline:\n\n1. **Naive Last-Value Forecast**: Predicts the next observation
  as identical to the current observation:\n   \hat{y}_{t+1}^{\text{naive}} = y_t\n\n2. **Fixed 3-Point Moving Average (FMA)**:
  Calculates the prediction as the arithmetic mean of the preceding three observations:\n   \hat{y}_{t+1}^{\text{fma}} = \frac{1}{3}
  \sum_{i=0}^{2} y_{t-i}\n\n3. **Adaptive Moving Average (AMA)**: Dynamically adjusts the lookback window size k_t at time
  step t based on rolling local volatility estimates \sigma_t, bounded between a minimum window k_{\min} and maximum window
  k_{\max}:\n   k_t = \text{clip}\left(\text{round}\left(k_{\base} \cdot \frac{\sigma_{\text{target}}}{\sigma_t + \epsilon}\right),
  k_{\min}, k_{\max}\right)\n   \hat{y}_{t+1}^{\text{ama}} = \frac{1}{k_t} \sum_{i=0}^{k_t-1} y_{t-i}\n\n## Evaluation Metrics
  and Statistical Testing\nPerformance is evaluated using Mean Squared Error (MSE), Root Mean Squared Error (RMSE), and Mean
  Absolute Error (MAE) computed over aligned evaluation intervals across all series instances:\n\n\text{MSE} = \frac{1}{N}
  \sum_{j=1}^{N} (y_j - \hat{y}_j)^2\n\nTo rigorously verify statistical significance, we conduct paired t-tests and Wilcoxon
  signed-rank tests between model error distributions.\n\n# Experiments and Results\n\nWe execute our experimental evaluation
  across the synthetic ensemble, recording instance-level error metrics for all three forecasting strategies.\n\n[FIGURE:fig2]\n\nTable
  1 summarizes the aggregate performance metrics and statistical significance test results across the synthetic evaluation
  ensemble.\n\n| Forecasting Model | Mean MSE | Mean RMSE | Mean MAE | Relative Improvement (vs Naive) | Paired t-test (p-value)
  |\n| :--- | :--- | :--- | :--- | :--- | :--- |\n| Naive Last-Value Baseline | 2.070 | 1.614 | 1.318 | Baseline (0.0%) |
  N/A |\n| Fixed 3-Point Moving Avg (FMA) | 1.712 | -- | -- | 17.29% reduction | 0.4115 (vs AMA) |\n| Adaptive Moving Average
  (AMA) | 1.660 | 2.056 | 1.770 | 19.81% reduction | 0.0210 (vs Naive) |\n\nAs detailed in Table 1 and Figure 2, the Adaptive
  Moving Average (AMA) achieves a mean MSE of 1.660, representing a 19.81% error reduction compared to the naive baseline
  mean MSE of 2.070. Furthermore, AMA outperforms the fixed 3-point moving average (MSE of 1.712). Paired t-test evaluation
  against the naive baseline yields a p-value of 0.0210, confirming statistical significance at the \alpha = 0.05 level. Additionally,
  Wilcoxon signed-rank tests confirm robust non-parametric significance (p = 1.87 \times 10^{-10}) across instance-level evaluations.\n\n#
  Discussion\n\nOur empirical investigation provides robust quantitative confirmation that adaptive moving average window
  sizing effectively navigates the fundamental trade-off between noise suppression and phase lag in time series forecasting.
  By dynamically adjusting lookback windows in response to local volatility, AMA achieves superior predictive accuracy compared
  to static fixed-window smoothers and naive baselines.\n\nHowever, several limitations warrant explicit discussion. First,
  while volatility-based adaptation successfully mitigates observation noise, extreme structural breaks or sudden regime shifts
  can still induce transient lag before the window sizing mechanism contracts. Second, our evaluation is currently restricted
  to synthetic generation parameters; validating AMA across empirical domains such as financial tick data and high-frequency
  IoT telemetry represents an important direction for future work.\n\n# Conclusion\n\nIn this paper, we investigated the predictive
  efficacy of an adaptive moving average (AMA) forecasting framework featuring rolling volatility-based window sizing. Our
  results demonstrate that AMA achieves a mean squared error of 1.660, outperforming the naive baseline MSE of 2.070 by 19.81%
  with verified statistical significance (p = 0.0210). These findings highlight the fundamental utility of dynamic lookback
  adaptation for robust short-horizon time series forecasting under stochastic volatility conditions.\n\n\bibliographystyle{plainnat}\n\bibliography{references}
summary: >-
  We proposed and evaluated an adaptive moving average forecasting framework with rolling volatility-based window sizing,
  achieving an MSE of 1.660 (19.81% reduction over naive baseline, p = 0.0210) across synthetic time series datasets.
</paper_text>

<available_figures>
--- Item 1 ---
id: fig1
figure_type: concept
title: Adaptive Moving Average Architecture
caption: >-
  End-to-end adaptive moving average forecasting pipeline: historical time series observations feed into a rolling volatility
  estimator, which dynamically computes lookback window size k_t to balance noise smoothing and phase lag before emitting
  the prediction.
image_gen_detailed_description: >-
  Horizontal flowchart, left to right. Three main connected boxes: 'Historical Time Series Observations' (gray), 'Rolling
  Volatility Estimator' (blue), and 'Adaptive Lookback Window Sizing (k_t) & Aggregation' (green). An arrow points from window
  sizing to 'Forecast Output \hat{y}_{t+1}' (orange). Clean white background, modern sans-serif typography, flat 2D design.
aspect_ratio: '21:9'
summary: >-
  System architecture diagram illustrating the adaptive moving average forecasting pipeline.
figure_path: figures/fig1_v0.jpg

--- Item 2 ---
id: fig2
figure_type: data
title: Performance Comparison Across Models
caption: >-
  Comparison of Mean Squared Error (MSE) across Naive Last-Value Baseline, Fixed 3-Point Moving Average (FMA), and Adaptive
  Moving Average (AMA). AMA achieves the lowest MSE (1.660), outperforming both baselines.
image_gen_detailed_description: >-
  Bar chart comparing Mean Squared Error across three forecasting models. Categories: Naive Baseline, Fixed 3-Point Moving
  Avg, Adaptive Moving Avg. Values (MSE): Naive Baseline = 2.070, Fixed 3-Point Moving Avg = 1.712, Adaptive Moving Avg =
  1.660. Y-axis label 'Mean Squared Error (MSE)', range 0.0 to 2.5. X-axis label 'Forecasting Model'. Clean white background,
  distinct colors for each bar.
aspect_ratio: '21:9'
summary: >-
  Bar chart comparing MSE performance across Naive, Fixed Moving Average, and Adaptive Moving Average models.
figure_path: figures/fig2_v0.pdf
</available_figures>

<figure_requirements>
CRITICAL: Include ALL figures from <available_figures>. No exceptions.

- Every figure MUST use \includegraphics{figures/filename.jpg}
- Do NOT skip, convert to tables, or describe without inserting
- Each needs: \begin{figure*|figure}[placement], \includegraphics, \caption, \label, \end{...} — pick env + placement by the figure's `aspect_ratio` field (see PLACEMENT below). Constrain every \includegraphics with `width=\linewidth,height=0.4\textheight,keepaspectratio` (single-column) or `width=\textwidth,height=0.45\textheight,keepaspectratio` (figure*). Use exactly these option keys — `max height=` is NOT valid LaTeX
- Use the `caption` field from each figure for \caption{...} — do NOT invent new captions
- Place figures where their [FIGURE:fig_id] markers appear in paper_text
- VERIFICATION: paper.tex MUST have exact same number of \includegraphics as <available_figures>
- Do NOT generate new figure images (no matplotlib, no PIL, no image generation). Use ONLY the pre-generated figures from <available_figures>. They were already created by a previous pipeline step.

PLACEMENT BY ASPECT RATIO (use the `aspect_ratio` field on each figure):
- `21:9` (architecture diagrams / hero figures): \begin{figure*}[!t] (full two-column width, top of page). The hero architecture diagram should appear EARLY in the paper — typically at the top of page 2. Marker placement in paper_text already determines this; preserve it.
- `16:9` (comparisons, multi-panel results): \begin{figure*}[!t] for full-width or \begin{figure}[!htbp] for single-column.
- `4:3` / `1:1` / `3:2` / `3:4` / `9:16`: \begin{figure}[!htbp] (single-column).
</figure_requirements>

<artifact_links>
The paper_text contains \footnote{Code: \url{...}} references linking to artifact source code
on GitHub. Include \usepackage{hyperref} and \usepackage{url}.
Preserve these exactly as-is — do not remove, rewrite, or convert them to plain text.
The URLs will not resolve yet (the repo is deployed after compilation) — do NOT try to verify or fix them.
</artifact_links>

<headings>
NEVER use inline math (``$...$``) inside ``\section{...}`` / ``\subsection{...}`` / ``\subsubsection{...}`` arguments — hyperref's bookmark builder errors out (``Token not allowed in a PDF string``) and the PDF outline breaks. If a section heading needs a math-looking term, use the text equivalent (``d star`` not ``$d^*$``, ``alpha-equivalent`` not ``$\alpha$-equivalent``) or wrap it in ``\texorpdfstring{$math$}{plain}``. Inline math inside body paragraphs is fine.
</headings>

FIRST, add ALL of these to your todo list using your task/todo-tracking tool:

CRITICAL: Todo content must be copied exactly as is written here, with NO CHANGES. These todos are intentionally detailed so that another LLM could read each one without any external context and understand exactly what it has to do.

<todos>
TODO 1. Read and STRICTLY follow these skills: aii-paper-to-latex, aii-semscholar-bib.
TODO 2. Review <paper_text> and <available_figures>. Copy all figure images into ./figures/ in your workspace. Count figures — MUST include every one. Plan placements per section. Build `./references.bib` via aii_semscholar_bib__fetch — collect DOIs/ArXiv IDs from <paper_text> and batch-fetch all BibTeX in one call. Do NOT fabricate entries.
TODO 3. Create `./paper.tex` per aii-paper-to-latex skill's setup, write ALL sections, insert ALL figures from <available_figures>, include `./references.bib` via \bibliography. Compile to PDF per skill's process. Fix errors.
TODO 4. CRITICAL VERIFICATION: Run `grep -c 'includegraphics' paper.tex`, confirm count equals figures in <available_figures>. If not, add missing figures. Verify `./paper.pdf` was created.
TODO 5. VISUAL REVIEW: Write Python script to convert EVERY page of paper.pdf to PNG at 150 DPI (use pdf2image or pymupdf). Then read ALL page screenshots — each page image costs ~1,600 tokens so a 15-page paper is only ~24K tokens. You MUST read every page. The ONLY exception is if all page images would not fit in your remaining context — in that case, read as many as fit and state which pages you are skipping and why. Check every page for layout issues, overlapping figures, cut-off text, bad spacing, formatting problems. Fix issues and recompile.
TODO 6. FINAL READ: Check page count (`pdfinfo paper.pdf` or pymupdf). Read entire paper.pdf — check for missing sections, unclear explanations, inconsistencies, typos. Fix and recompile. The ONLY exception is if all pages would not fit in your remaining context — in that case, read as many pages as fit and state which pages you are skipping and why.
</todos>

---

Output the result as JSON to: `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json`

JSON Schema:
```json
{
  "$defs": {
    "FullPaperExpectedFiles": {
      "description": "All expected output files from full paper generation.",
      "properties": {
        "paper_tex_path": {
          "description": "Path to LaTeX source file. Example: 'paper.tex'",
          "title": "Paper Tex Path",
          "type": "string"
        },
        "paper_pdf_path": {
          "description": "Path to compiled PDF. Example: 'paper.pdf'",
          "title": "Paper Pdf Path",
          "type": "string"
        },
        "references_bib_path": {
          "description": "Path to BibTeX bibliography file. Example: 'references.bib'",
          "title": "References Bib Path",
          "type": "string"
        },
        "figure_paths": {
          "description": "Paths to all figure image files. Example: ['figures/fig1_v0.jpg', 'figures/fig2_v0.jpg']",
          "items": {
            "type": "string"
          },
          "title": "Figure Paths",
          "type": "array"
        }
      },
      "required": [
        "paper_tex_path",
        "paper_pdf_path",
        "references_bib_path",
        "figure_paths"
      ],
      "title": "FullPaperExpectedFiles",
      "type": "object"
    }
  },
  "description": "Full paper \u2014 structured output from paper generation.",
  "properties": {
    "title": {
      "description": "Paper title in plain, everyday language \u2014 short and jargon-free so a non-expert grasps it at a glance. Aim for about 4-8 words (~40 characters).",
      "maxLength": 90,
      "minLength": 12,
      "title": "Title",
      "type": "string"
    },
    "summary": {
      "description": "Brief summary of the generated paper: sections written, figures included, compilation status",
      "maxLength": 5000,
      "minLength": 500,
      "title": "Summary",
      "type": "string"
    },
    "out_expected_files": {
      "$ref": "#/$defs/FullPaperExpectedFiles",
      "description": "All output files you created. Must include paper.tex, paper.pdf, references.bib, and paths to all figure files."
    }
  },
  "required": [
    "title",
    "summary",
    "out_expected_files"
  ],
  "title": "FullPaper",
  "type": "object"
}
```

IMPORTANT: this task is NOT complete until `/ai-inventor/aii_data/users/admin/runs/run_7w-DGZLHnN_M/4_gen_paper_repo/_4_assemble_paper/paper/workspace/.sdk_openhands_agent_struct_out.json` exists and contains JSON matching the schema above.
````

### [2] HUMAN-USER prompt · 2026-08-01 19:33:05 UTC

```
Test whether a 3-point moving average beats a naive last-value forecast on a short synthetic series. Keep the investigation minimal.
```

### [3] SKILL-INPUT — aii-paper-to-latex · 2026-08-01 19:33:07 UTC

The agent loaded the **aii-paper-to-latex** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-paper-to-latex
description: LaTeX paper assembly and compilation. Covers document setup, figure inclusion from pre-generated JPEGs, compilation process, and output files. Use when assembling a paper from pre-written text and pre-generated figures into a compiled PDF.
---

## LaTeX Paper Assembly

Assembles a research paper from paper text, pre-generated figure JPEGs, and bibliography into a compiled PDF.

### Document Setup

```latex
\documentclass[11pt,letterpaper]{article}
\usepackage{graphicx, geometry, amsmath, hyperref, natbib, booktabs, xcolor, listings}
\geometry{margin=1in}
\hypersetup{colorlinks=true, linkcolor=black, citecolor=black, urlcolor=black}
```

### Figure Inclusion

CRITICAL: Include ALL figures. Every figure MUST appear in the paper.

```latex
\begin{figure}[!htbp]
  \centering
  \includegraphics[width=0.92\textwidth,keepaspectratio]{figures/filename.jpg}
  \caption{Descriptive caption.}
  \label{fig:label}
\end{figure}
```

Rules:
- ALWAYS use `[!htbp]` float placement (NOT `[t]` or `[h]` alone)
- ALWAYS constrain with `width` and `keepaspectratio` to prevent page takeover
- Every figure needs `\caption`, `\label`, and a `\ref` in the text
- Do NOT convert figures to tables or describe them without inserting the image
- Do NOT skip any figures

### Compilation Process

Run each command separately (do NOT chain with `&&` — pdflatex often exits non-zero on warnings, which would skip bibtex and leave citations as `??`):

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

All four commands are required. Skipping bibtex causes `??` in all citations.
Fix any errors between runs. Verify `./paper.pdf` was created.

### Output Files

- `./paper.tex` — LaTeX source
- `./references.bib` — bibliography file
- `./paper.pdf` — compiled PDF
- `./figures/*.jpg` — all figure images (pre-generated, copied into workspace)
````

### [4] SKILL-INPUT — aii-semscholar-bib · 2026-08-01 19:33:07 UTC

The agent loaded the **aii-semscholar-bib** skill; its `SKILL.md` (the instructions injected into the agent's context) follows verbatim.

````
---
name: aii-semscholar-bib
description: Build bibliographies using Semantic Scholar. Batch-fetch BibTeX for papers by DOI, ArXiv ID, or title. Use when writing papers, generating reference lists, or building .bib files.
---

## Tool: `aii_semscholar_bib__fetch`

Batch-fetch BibTeX entries from Semantic Scholar. Pass all references in a single call — the tool handles batching internally.

### How it works

1. **DOI/ArXiv refs** → batched into POST /paper/batch calls (up to 500 per API call, auto-chunked)
2. **Title-only refs** → individual GET /paper/search/match (1s delay between)
3. **Post-process** → fix entry type, fix citation key (AuthorYYYY), inject DOI

The ability server runs a single worker (`max_threads: 1`). Multiple concurrent tool calls are queued — each runs independently (no cross-request aggregation). Batching happens within each request.

### Input format

```json
{
  "references": [
    {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
    {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
    {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
  ]
}
```

Each reference object can have:
- `doi` — DOI string (ArXiv DOIs like `10.48550/arXiv.XXXX.XXXXX` auto-convert to ArXiv IDs)
- `arxiv` — ArXiv ID (e.g. `"2305.14325"`)
- `title` — Paper title (used for search/match when no DOI/ArXiv)
- `author` — First author last name (for cleaner citation key)
- `year` — Publication year (int, for citation key)

At least one of `doi`, `arxiv`, or `title` is required per reference.

### Output format

```json
{
  "success": true,
  "bib_text": "@inproceedings{Vaswani2017, ...}\n\n@article{Wei2022, ...}",
  "total": 3,
  "found": 3,
  "failed_count": 0,
  "entries": [{"citation_key": "Vaswani2017", "bibtex": "...", "title": "...", "doi": "...", "arxiv": ""}],
  "failed": []
}
```

### Workflow

1. Collect DOIs, ArXiv IDs, or titles for all papers you need to cite
2. Call `aii_semscholar_bib__fetch` with the full list in **one call**
3. Save `bib_text` from the response to your `references.bib` file
4. Check `failed` — for any missed papers, follow the **fallback procedure** below

### Fallback for failed references (MANDATORY)

NEVER fabricate BibTeX. For each failed reference:
1. **WebSearch** for `"Title" author year` (try `site:arxiv.org` too)
2. **WebFetch** the paper page → extract title, authors, year, venue, DOI/ArXiv ID
3. If DOI/ArXiv found → retry `aii_semscholar_bib__fetch` with it
4. Last resort: write BibTeX by hand using **only verified info from the actual paper page**

---

### CLI (for manual use / debugging)

```bash
SKILL_DIR="$(git rev-parse --show-toplevel 2>/dev/null || echo /ai-inventor)/.claude/skills/aii-semscholar-bib" && \
$SKILL_DIR/../.ability_client_venv/bin/python $SKILL_DIR/scripts/aii_semscholar_bib__fetch.py --refs '[
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017},
  {"arxiv": "2201.11903", "author": "Wei", "year": 2022},
  {"title": "Tree of Thoughts", "author": "Yao", "year": 2023}
]'
```

`--json, -j` — output raw JSON instead of .bib text

**If the script fails** with a connection error (ability server not running): create a local `.venv`, install server deps from `server_requirements.txt` into it, then import the `@aii_ability` function from the script and call it directly — bypassing the server:
```bash
uv venv .venv --python=3.12 && uv pip install --python=.venv/bin/python -r "$SKILL_DIR/scripts/server_requirements.txt"
```
````
