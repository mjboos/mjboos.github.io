# Projects

## At Fab AI

### Benchmarks for early-grade literacy in English and Kiswahili

Children learning to read need decodable text: passages that use only the
letter-sounds they have been taught so far. In Kiswahili and many other languages
of low- and middle-income countries such text is scarce, and language models could
help write it, if they can be trusted to. With IDinsight and Kiswahili literacy
experts, and grounded in Kenya's Tusome curriculum, we built a ladder of three
benchmarks: does the model know the language, can it tell which words a given
learner cannot yet decode, and can it write decodable text. Separate benchmarks
show developers which skill fails rather than one aggregate score. I was tech lead
for two of them.

The results show a deployment gap. On decodability, top cloud models score 94–99
(adjusted balanced accuracy) in both languages, while models small enough for a
phone or tablet reach at most 35 in English and 43 in Kiswahili, and those are the
models that can run where decodable text is most needed.
% TODO(Moritz): confirm you are an author on the best-paper paper; delete the
% next sentence if not.
The paper describing the full ladder won best paper at the GlobalSouthAI workshop
at NeurIPS 2026.

[Linguistic Knowledge Benchmark](https://arxiv.org/abs/2611.34823) |
[Decodability Assessment Benchmark](https://arxiv.org/abs/2612.11601) |
[Try the decodability checker](https://decodability-checker.idinsight.io/) |
[Code](https://github.com/Fab-Inc/qa-benchmarks-monorepo) |
[Leaderboards](https://www.fab-ai.org/benchmarks)

---

### Evaluating educational materials with LLM-as-judge

How do you tell whether an LLM's output is any good when "good" is a pedagogical
judgement rather than a string match? At Fab AI I led the design and deployment of
an LLM-as-judge system that scores lesson plans, storybooks and textbooks against
rubrics built with education specialists.

The useful result was methodological: framing criteria as binary checks with
explicit fail conditions, rather than graded scales, reached 87% human–LLM
agreement against a 91.8% human–human ceiling — consistent across GPT-5, Claude
and Gemini. The rubrics and workflow are now used by external organisations to
assess education technology.

[Read the report](https://content-curation-report.netlify.app/) for the full
methodology and results, or see
[Fab AI's page on evaluating educational materials](https://www.fab-ai.org/quality/evaluating-educational-materials).

---

## Earlier research

### Deep auditory encoding with self-attention to predict brain activity

[This library](https://github.com/mjboos/selfattention_audio) allows you to train a recurrent DNN (a GRU) and learn a self-attention mechanism that weighs hidden states - the resulting weighted tensor is used to predict brain activity (or whatever you choose as a target).
It also contains many variations of this model type (shared attention between targets, multi-head attention etc) and some functions for visualizing the computed attention weights on a spectrogram.

The general idea is captured in this figure:

![Schematic of the GRU self-attention encoding model](images/gru_attention_model.png)

Read more in [this blogpost](blog/2022/deep-auditory-encoding-attention)!

---

### A BIDS app implementing voxel-wise encoding models in fMRI using Docker

The [voxel-wise encoding BIDS app](https://mjboos.github.io/voxelwiseencoding) is a suite of Python tools for preprocessing fMRI and stimulus data, temporally aligning them, creating a lagged stimulus representation and training and validating voxel-wise encoding models using Ridge regression with hyperparameter search. If you don't want to bother with a full Python installation, or want to run your analyses on a HPC cluster, you can easily use a Docker image for a smooth and reproducible workflow.

![Schematic of the voxel-wise encoding BIDS app workflow](images/scheme_BIDS_encoding.png)

See [this blogpost](blog/2020/voxelwise-encoding-bids.ipynb) to learn more!

---

### Open source contributions

Alongside my own libraries I contribute to packages in the scientific Python
ecosystem:

- **[Nilearn](https://nilearn.github.io)** — machine learning for neuroimaging.
- **[skrub](https://skrub-data.org)** — machine learning with dirty categorical
  data, including the fuzzy-matching tools I wrote about in
  [this post](blog/2021/unsupervised-typo-finder.md).
