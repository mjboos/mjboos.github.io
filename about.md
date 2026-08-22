# About Me

I'm based in Brighton, UK, and I head data science at FabAI. My work runs along
two tracks of roughly equal weight.

One is rigorous evaluation of LLM systems: benchmark design, rubric methodology,
LLM-as-judge pipelines, and the AI engineering that gets them into production. The
other is machine learning and Bayesian statistics: hierarchical models, causal
inference with DAGs, deep learning, and the data engineering that keeps any of it
trustworthy.

They aren't separate skills. Most evaluation I encounter is either a leaderboard
number with no error bars or a vibes check dressed up as a metric. The harder
version — measured against a human agreement ceiling, reproducible across model
families, explicit about where it stops being reliable — is a measurement problem
before it is an LLM problem. Eleven years of doing statistics on noisy data is
what makes that version tractable.

## What I'm working on now

At FabAI I lead data science for the Quality Assurance Facility, a programme
evaluating frontier and small language models for education in low- and
middle-income countries.

Most of my time goes to a question that turns out to be surprisingly hard: how do
you tell whether an LLM's output is actually any good, when "good" is a
pedagogical judgement rather than a string match? I led the design and deployment
of an LLM-as-judge system that scores lesson plans, storybooks and textbooks
against rubrics built with education specialists. The interesting result was
methodological — framing criteria as binary checks with explicit fail conditions,
rather than graded scales, got us to 87% human–LLM agreement against a 91.8%
human–human ceiling, consistent across GPT-5, Claude and Gemini. Measuring against
that ceiling is the part I'd argue for: 87% means little on its own, but 87
against 91.8 says the remaining gap is mostly the same ambiguity human raters
disagree about, not model error. The
rubrics and workflow are now used by external organisations to assess education
technology.

More recently I've been designing a benchmark suite with education experts to test
whether models can generate reading material matched to a learner's phonics level,
in English and Kiswahili — multilingual evaluation where the constraint isn't
fluency but controlled difficulty. I'm tech lead for two of those benchmarks,
directing a five-person team across two organisations.

Alongside the modelling I've spent a lot of effort on engineering rigour: code
review, project standards, and a benchmarking pipeline on GCP that automated what
used to be manual model onboarding.

## Machine learning and statistics

I spent four years at [eyeo](https://eyeo.com), finishing as Staff Data Scientist.
The work I'm proudest of there started as a data-quality investigation: telemetry
problems were masking a double-digit percentage user loss, and building Bayesian
hierarchical models to interpolate the missing data turned an unusable dataset
back into something we could forecast from. That finding ended up shaping company
strategy. I also became the go-to person for retention and revenue analysis,
presenting to C-level executives, and designed an ML-powered ad monitoring system
that raised problematic-ad detection by 580% while cutting manual review by 90%,
for a user base of around 250 million.

Before industry I was a researcher at the University of Oldenburg and a visiting
researcher at Columbia University, working on the neural basis of speech
processing. I used machine learning on human neural data with a focus on
interpretability and sparse coding, and built research software that other people
are still using. I completed all the research requirements for a PhD in
computational cognitive neuroscience, including two first-author publications,
then moved to industry rather than finishing the write-up.

## What I work with

- **LLMs** — LLM-as-judge, evaluation and benchmark design, rubric development,
  structured output, multilingual evaluation
- **Statistics** — Bayesian and frequentist modelling, causal inference, DAGs, MRP
- **Machine learning** — deep learning, linear and non-linear regression and
  classification, unsupervised learning
- **Languages** — Python, SQL
- **Tooling** — NumPy, Pandas, scikit-learn, PyTorch, PyMC, Airflow, Docker, GCP

## Beyond the day job

I've mentored junior data scientists at the University of Sussex, line-managed two
data scientists at FabAI — mentoring one through to a first-author publication —
and supervised five Master's research projects in Oldenburg. I contribute to open
source, mostly [Nilearn](https://github.com/nilearn/nilearn/) for neuroimaging ML
and [skrub](https://github.com/skrub-data/skrub) for machine learning on dirty
categorical data, and I've released a couple of my own libraries, which you can
find under [Projects](projects.md). I've presented my work at five conferences,
and in 2019 won an academic exchange grant to develop a speech recognition model
informed by neuronal data.

## Contact

- **Email**: [moritz.boos@gmail.com](mailto:moritz.boos@gmail.com)
- **GitHub**: [mjboos](https://github.com/mjboos)
- **LinkedIn**: [moritz-boos](https://www.linkedin.com/in/moritz-boos-26b6021a5)
- **Google Scholar**: [Profile](https://scholar.google.de/citations?user=iMjcWsAAAAAJ)
- **Twitter**: [@mjoboos](https://twitter.com/mjoboos)
