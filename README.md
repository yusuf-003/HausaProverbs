# HausaProverbs

**A Multi-Dialectal Hausa Proverbs Dataset and Benchmark for Evaluating AI Understanding**

## About the Project

HausaProverbs is a research project aimed at collecting, documenting, and analysing Hausa proverbs from different Hausa-speaking communities.

Hausa proverbs (*Karin Magana*) carry linguistic, cultural, and social knowledge. Understanding them often requires more than interpreting their literal words. It requires knowledge of context, figurative meaning, and cultural practices.

This project aims to develop a well-documented and culturally grounded dataset that can support research in Natural Language Processing (NLP), low-resource languages, and the evaluation of Large Language Models (LLMs).

## Project Objectives

The project aims to:

1. Collect Hausa proverbs from different Hausa-speaking communities and regions.
2. Document their literal meanings, figurative meanings, and usage contexts.
3. Identify regional variations and alternative forms of proverbs.
4. Develop a validated and structured Hausa proverb dataset.
5. Establish a benchmark for evaluating how well AI models understand and interpret Hausa proverbs.

## Dataset Scope

The initial target is to collect as much as possible 10+ Hausa proverbs**.

Each proverb will be documented using relevant information, where available:

| Field | Description |
|---|---|
| Proverb | Original Hausa proverb |
| Literal meaning | Direct or word-for-word meaning |
| Figurative meaning | Intended or implied meaning |
| Hausa explanation | Explanation in Hausa |
| English explanation | Explanation in English |
| Theme | Main topic or category |
| Usage context | Situation in which the proverb is used |
| Region/Dialect | Known geographical or linguistic variation |
| Variants | Alternative forms of the proverb |
| Source | Origin or source of the contribution |
| Validation status | Current verification status |

Not every field must be completed during initial collection. Missing information will be investigated and validated during annotation.

## Data Collection

Proverbs will be collected through:

- Contributions from native Hausa speakers.
- Oral knowledge shared by family members, elders, teachers, and community members.
- Published Hausa proverb collections and relevant academic literature.
- Other credible sources, subject to verification.

Contributors are encouraged to provide the proverb in its original form and include its meaning, usage, region, and known variations where possible.

## Data Validation

Collected entries will undergo a review process to:

- Identify duplicate entries.
- Distinguish genuine regional variants from spelling differences.
- Verify literal and figurative meanings.
- Review cultural and contextual interpretations.
- Maintain the original wording of each proverb.

Unverified entries will remain marked as pending until sufficient information is available.

## Repository Structure

The repository is organised as follows:

```text
HausaProverbs/
│
├── README.md
├── CONTRIBUTING.md
├── LICENSE
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── benchmark/
│
├── docs/
├── annotation/
└── scripts/
```

## Intended Applications

The dataset is intended to support:
_ Hausa Language presentation in AI race.
- Hausa NLP research.
- Low-resource language research.
- Figurative language and proverb understanding.
- Cultural knowledge representation.
- Evaluation of multilingual and Hausa-capable AI models.
- Development of culturally aware language technologies.

## Contribution

Contributions from Hausa speakers, researchers, linguists, teachers, and interested individuals are welcome.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for information about submitting proverbs and contributing to the project.

## Research and Publication

This is an ongoing research project. Further information about the dataset, annotation methodology, benchmark design, and evaluation results will be documented as the project progresses.

## Acknowledgement

We appreciate the contributions of Hausa-speaking communities and individuals who help preserve and document Hausa oral knowledge.

---
**HausaNLP
**Project:** HausaProverbs  
**Research Area:** Natural Language Processing, Low-Resource Languages, and AI Evaluation  
**Status:** Data Collection and Development