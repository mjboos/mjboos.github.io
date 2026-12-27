# Publications

## 2026

### From Linguistic Knowledge to Decodable Text: A Benchmark Ladder for Kiswahili Literacy

**Boos, M.**, Lelièvre, M., You, S., Dodge, E., Murray, T., Mwangi, E. N., Vasselli, J., & Garrod, O. G. B. (2026). From Linguistic Knowledge to Decodable Text: A Benchmark Ladder for Kiswahili Literacy. *GlobalSouthAI workshop at NeurIPS 2026*. **Best paper award.**

Early readers need decodable text, which uses only the letter-sounds they have been taught so far, but it is scarce in Kiswahili and many other languages. AI-generated text could close this gap, if we can measure how good it is. We introduce a set of benchmarks for the skills that writing decodable text depends on: linguistic knowledge, decodability assessment, and decodable text generation. Joint work with IDinsight.

[Workshop page](https://neurips.cc/virtual/2026/affinity-event/137769)

---

### The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read?

**Boos, M.**\*, Mwangi, E.\*, You, S.\*, Lelièvre, M., Vasselli, J., Murray, T., Dodge, E., & Garrod, O. G. B. (2026). The Decodability Assessment Benchmark: Can Language Models Identify the Words a Learner Cannot Yet Read? *arXiv preprint arXiv:2612.11601*. \*Equal contribution.

To generate decodable text, a model has to judge which words a given learner can and cannot yet read. We introduce a benchmark that measures this: given a text and what a learner has been taught, the model has to list every word the learner cannot yet decode. Across 991 English and 1,000 Kiswahili items, the best cloud models score between 94 and 99 (adjusted balanced accuracy, where 0 is chance and 100 is perfect), while models small enough to run on a phone or tablet reach at most 35 in English and 43 in Kiswahili. Joint work with IDinsight.

[Preprint](https://arxiv.org/abs/2612.11601) | [Code](https://github.com/Fab-Inc/qa-benchmarks-monorepo/tree/main/packages/decodability) | [Demo](https://decodability-checker.idinsight.io/)

---

### The Linguistic Knowledge Benchmark: Do Language Models Know the Foundations of Early-Grade Literacy?

Lelièvre, M., Mackintosh, A., Andrews, D., Murray, T., **Boos, M.**, & Garrod, O. G. B. (2026). The Linguistic Knowledge Benchmark: Do Language Models Know the Foundations of Early-Grade Literacy? *arXiv preprint arXiv:2611.34823*.

Before language models can support early-grade literacy, they need to know how the language being taught works. We introduce the Linguistic Knowledge Benchmark, built from curriculum documents, teacher guides and pupil books, with 135 items in Kiswahili and 137 in English. Frontier models exceed 90% accuracy in both languages, but smaller models do much worse, particularly in Kiswahili: those that can run on a phone or tablet average 47% in English and 24% in Kiswahili.

[Preprint](https://arxiv.org/abs/2611.34823) | [Code](https://github.com/Fab-Inc/qa-benchmarks-monorepo) | [Sample data](https://huggingface.co/collections/AI-for-Education/linguistic-knowledge-benchmark) | [Leaderboard](https://www.fab-ai.org/benchmarks?benchmarkType=foundational-literacy&benchmark=LK-sw&pageView=table&modelMode=default&dataset=&price=10&models=%5B%5D)

---

### Edu-QuRating: Multi-Dimensional Educational Data Curation with Distilled Pairwise Judgements

Garrod, O. G. B., Ince, R. A. A., Liu, M., Huti, M., **Boos, M.**, Waldock, A., Andrews, D., Alonso-Kropil, R., & Atherton, P. (2026). Edu-QuRating: Multi-Dimensional Educational Data Curation with Distilled Pairwise Judgements. *arXiv preprint arXiv:2609.09425*.

Filters for educational training data usually reduce educational value to a single score. We introduce Edu-QuRating, a pipeline that distils an LLM judge's pairwise preferences into models that score text on six educational criteria. The best of these models matches held-out judgements with a mean accuracy of 0.917, and we use the scores both to filter pre-training data and as a reward signal in post-training.

[Preprint](https://arxiv.org/abs/2609.09425)

---

### Visual Reasoning Benchmark: Evaluating Multimodal LLMs on Classroom-Authentic Visual Problems from Primary Education

Huti, M., Mackintosh, A., Waldock, A., Andrews, D., Lelièvre, M., **Boos, M.**, Murray, T., Atherton, P., Ince, R. A. A., & Garrod, O. G. B. (2026). Visual Reasoning Benchmark: Evaluating Multimodal LLMs on Classroom-Authentic Visual Problems from Primary Education. *arXiv preprint arXiv:2602.12196*.

AI models reason well over text, but reasoning over spatial and relational structure remains a bottleneck — particularly in early-grade maths, which leans heavily on visuals. We introduce the Visual Reasoning Benchmark (VRB), built from 701 questions sourced from primary school examinations in Zambia and India, covering reasoning by analogy, pattern completion, and spatial matching. Using unedited, minimal-text images, we find a "jagged frontier" of capability: models do reasonably well at static skills like counting and scaling, but hit a distinct "spatial ceiling" on dynamic operations such as folding, reflection, and rotation.

[Preprint](https://arxiv.org/abs/2602.12196) | [Summary](https://www.fab-ai.org/resources/research-paper/the-spatial-ceiling) | [Leaderboard](https://www.fab-ai.org/initiatives/ai-for-education/edtech-quality/benchmarks?benchmark=VISUAL_REASONING&models=%5B%5D&cost=10&pageView=table)

---

## 2021

### Generalizable dimensions of human cortical auditory processing of speech in natural soundscapes

**Boos, M.**, Lücke, J., & Rieger, J. W. (2021). Generalizable dimensions of human cortical auditory processing of speech in natural soundscapes: A data-driven ultra high field fMRI approach. *NeuroImage*, 237, 118106.

Speech comprehension in natural soundscapes rests on the ability of the auditory system to extract speech information from a complex acoustic signal with overlapping contributions from many sound sources. Here we reveal the canonical processing of speech in natural soundscapes on multiple scales by using data-driven modeling approaches to characterize sounds to analyze ultra high field fMRI recorded while participants listened to the audio soundtrack of a movie.

[Paper link](https://www.sciencedirect.com/science/article/pii/S1053811921003839)

---

## 2020

### The role of auxiliary parameters in evaluating voxel-wise encoding models for 3T and 7T BOLD fMRI data

**Boos, M.**, Guntupalli, J. S., Rieger, J. W., & Hanke, M. (2020). The role of auxilliary parameters in evaluating voxel-wise encoding models for 3T and 7T BOLD fMRI data. *bioRxiv*

In neuroimaging, voxel-wise encoding models are a popular tool to predict brain activity elicited by a stimulus. To evaluate the accuracy of these predictions across multiple voxels, one can choose between multiple quality metrics. However, each quality metric requires specifying auxiliary parameters such as the number and selection criteria of voxels, whose influence on model validation is unknown.

[Paper link](https://www.biorxiv.org/content/10.1101/2020.04.07.029397v2) | [Code](https://github.com/psychoinformatics-de/studyforrest-paper-pandoraencoding)

---

## 2016

### Probabilistic inference: task dependency and individual differences of probability weighting revealed by hierarchical Bayesian modeling

**Boos, M.**, Seer, C., Lange, F., & Kopp, B. (2016). Probabilistic inference: task dependency and individual differences of probability weighting revealed by hierarchical Bayesian modeling. *Frontiers in psychology*, 7, 755.

We use Hierarchical Bayesian Modelling to compare models of decision making under uncertainty with varying degrees of inter-individual differences.

[Paper link](https://www.frontiersin.org/articles/10.3389/fpsyg.2016.00755/full)
