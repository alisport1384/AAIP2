---
language:
- fa
- en
license: other
homepage: https://github.com/AmiraliFirouzi/Persian-SFT-Builder
task_categories:
- question-answering
- text-generation
configs:
- config_name: fa
  data_files:
  - split: train
    path: fa-00000-of-00001.parquet
- config_name: fa_replay
  data_files:
  - split: train
    path: fa_replay-00000-of-00001.parquet
size_categories:
- 100K<n<1M
tags:
- persian
- farsi
- sft
- instruction-tuning
- chain-of-thought
- thinking
- qwen3
- multi-turn
---

# Persian SFT Master — 102K

**Persian instruction, conversation, reasoning, coding, mathematics, and capability-replay dataset for supervised fine-tuning of large language models.**


**🔗 github repository:** [Persian-SFT-Builder](https://github.com/AmiraliFirouzi/Persian-SFT-Builder)

`Persian SFT Master` is a curated dataset containing approximately **102K training examples**, primarily focused on Persian instruction following and conversational capabilities.

The dataset was designed with the **Qwen3 family** in mind, while remaining usable with other chat-based large language models.

It provides two configurations:

* **`fa`** — Persian-focused training data
* **`fa_replay`** — Persian data combined with English capability-replay samples

The dataset covers:

* Instruction following
* Question answering
* Multi-turn conversation
* General knowledge
* Reasoning
* Mathematics
* Programming
* Tool / function calling
* Text generation
* Rewriting
* Thinking-style responses

---

## 📦 Configurations

| Configuration |     Samples | Description                                     |
| ------------- | ----------: | ----------------------------------------------- |
| `fa`          |  **84,612** | Persian-focused dataset                         |
| `fa_replay`   | **101,914** | Persian dataset + 17,302 English replay samples |

### `fa`

The `fa` configuration contains **84,612 samples** focused on Persian language capabilities.

It is intended for training scenarios where Persian specialization is the primary objective.

### `fa_replay`

The `fa_replay` configuration contains the Persian dataset together with **17,302 English replay samples**.

The replay data is intended to help preserve general capabilities during continued supervised fine-tuning, including:

* General instruction following
* Mathematics
* Programming
* Reasoning
* Tool/function calling
* General language-model capabilities

This configuration can be useful when adapting a multilingual model toward Persian while attempting to reduce capability loss outside Persian.

---

# 🚀 Usage

Install the Hugging Face `datasets` library:

```bash
pip install -U datasets
```

Load the Persian configuration:

```python
from datasets import load_dataset

dataset = load_dataset(
    "amiralifirouzi/Persian-SFT-102K",
    "fa",
    split="train",
)

print(dataset)
```

Load the replay configuration:

```python
from datasets import load_dataset

dataset = load_dataset(
    "amiralifirouzi/Persian-SFT-102K",
    "fa_replay",
    split="train",
)

print(dataset)
```

Inspect an example:

```python
print(dataset[0])
```

---

# 🧾 Dataset Schema

Each record contains a standard chat-format `messages` field together with provenance, task, reasoning, length, and quality-control metadata.

| Field                | Description                                                                 |
| -------------------- | --------------------------------------------------------------------------- |
| `messages`           | Chat messages containing `system`, `user`, `assistant`, and/or `tool` roles |
| `id`                 | Stable sample identifier                                                    |
| `source`             | Original dataset/source                                                     |
| `source_subset`      | Original subset when available                                              |
| `task`               | High-level task category                                                    |
| `thinking`           | Whether the sample contains explicit reasoning/thinking                     |
| `reasoning`          | Separate reasoning field for applicable Persian reasoning samples           |
| `synthetic_or_human` | Provenance indicator                                                        |
| `original_language`  | Original language of the sample                                             |
| `length_chars`       | Character count                                                             |
| `length_tokens`      | Token count measured using the Qwen3 tokenizer and chat template            |
| `qc_flags`           | Quality-control and evaluation-overlap flags                                |

### Example record

```json
{
  "messages": [
    {
      "role": "user",
      "content": "..."
    },
    {
      "role": "assistant",
      "content": "..."
    }
  ],
  "id": "...",
  "source": "...",
  "task": "...",
  "thinking": false
}
```

---

# 🧠 Thinking and Reasoning Data

Thinking and reasoning samples are represented according to their original source format.

## Persian reasoning samples

For Persian sources where reasoning is available separately, the reasoning is stored in the dedicated:

```text
reasoning
```

field.

This keeps the reasoning content separate from the final assistant response.

## Replay reasoning samples

Some English replay sources contain reasoning inline inside the assistant message, including `<think>` blocks.

These samples are preserved according to their upstream representation.

### Important

**Do not manually add `<think>` tags to the dataset.**

When training or serving the target model, use the **official chat template provided by that model**.

The correct rendering of thinking content is model- and template-dependent.

---

# 🧩 Data Sources

The dataset combines multiple existing datasets and subsets.

| Source                           | Samples | Main Role                                                  |
| -------------------------------- | ------: | ---------------------------------------------------------- |
| FarsInstruct                     |  20,000 | Multi-task Persian instruction following                   |
| Replay — HuggingFaceTB/smoltalk2 |  17,302 | General capability replay                                  |
| PersianSyntheticQA               |  15,000 | Question answering across 50 domains                       |
| Maux-Persian-SFT                 |  24,967 | Persian conversation, reasoning, and tool/function calling |
| Persian-NoRobots                 |   9,500 | Generation, rewriting, chat, and system-oriented tasks     |
| Persian-Wikipedia-Instruct       |   4,000 | Encyclopedic knowledge and QA                              |
| MauxGPT-SFT                      |   2,500 | Casual multi-turn conversation                             |
| Persian-Alpaca-Reasoning         |   2,124 | Persian chain-of-thought reasoning                         |
| PersianGK                        |   2,000 | General knowledge and multi-turn interaction               |
| Aya — Persian subset             |   1,505 | Human-annotated multilingual data                          |
| PersianMathSFT                   |   1,000 | Mathematical reasoning in Persian                          |
| JumpShift — FA                   |   1,000 | Persian coding assistance                                  |
| Persian-Thinking                 |     983 | Persian thinking-style reasoning                           |

> The listed source counts represent the documented contributions to the final dataset. Individual upstream datasets may contain multiple subsets or source components.

---

# 📊 Dataset Statistics

| Metric                   |       `fa` | `fa_replay` |
| ------------------------ | ---------: | ----------: |
| Samples                  | **84,612** | **101,914** |
| Explicit thinking        |       3.7% |       11.4% |
| Structured CoT*          |       ~18% |        ~20% |
| Token length — p50       |        460 |         470 |
| Token length — p90       |      1,700 |       1,754 |
| Token length — p99       |      6,000 |       6,348 |
| Multi-turn conversations |          ✅ |           ✅ |

* Structured CoT includes step-by-step reasoning-style responses and is an approximate statistic rather than a strict annotation category.

---

# 🛡️ Quality Control

A major design principle of this dataset is **transparent quality control**.

Potentially problematic examples are represented through the `qc_flags` field so that users can apply filtering appropriate to their own training or evaluation setup.

**No sample was removed solely because it received a QC flag.**

## QC Flags

| Flag                        | Count | Meaning                                            |
| --------------------------- | ----: | -------------------------------------------------- |
| `exact_dup_cross_source`    |    58 | Exact duplicate appearing across different sources |
| `contamination_parsinlu_mc` |   313 | Potential overlap with ParsiNLU-MC                 |
| `contamination_permmlu`     |    21 | Potential overlap with PerMMLU                     |
| `near_dup_conflict`         |    29 | Highly similar question with conflicting answers   |
| `len_over_8k_tokens`        |   146 | More than 8K Qwen3 tokens including chat template  |

According to the current audit:

**101,494 / 101,914 samples carry no QC flags.**

---

# 🔎 Filtering QC Flags

Users can filter samples according to their own requirements.

For example, to remove samples flagged for benchmark contamination:

```python
dataset = dataset.filter(
    lambda row: not any(
        flag.startswith("contamination")
        for flag in row["qc_flags"]
    )
)
```

To remove every sample carrying a QC flag:

```python
dataset = dataset.filter(
    lambda row: len(row["qc_flags"]) == 0
)
```

---

# 🔬 Data Construction

The dataset was created through a multi-stage preparation and quality-control pipeline.

```text
Existing source datasets
        ↓
Source-specific validation
        ↓
Stratified sampling
        ↓
Task / domain balancing
        ↓
Persian-aware normalization
        ↓
Exact duplicate detection
        ↓
Targeted near-duplicate detection
        ↓
Length audit
        ↓
Qwen3 tokenizer audit
        ↓
Benchmark contamination checks
        ↓
QC flag generation
        ↓
Global shuffle
        ↓
Final dataset
```

## Sampling

Source-specific sampling constraints were used to improve diversity and prevent a small number of large sources from dominating the final distribution.

The pipeline considers factors such as:

* Task distribution
* Domain coverage
* Template diversity
* Per-source limits
* Per-domain limits
* Reproducible random seeds

## Deduplication

The preparation pipeline includes:

* Exact duplicate detection
* Cross-source duplicate auditing
* Targeted near-duplicate detection
* Similar-question conflict detection

## Length Audit

Token lengths are measured using the **Qwen3 tokenizer together with the chat template**.

This provides a more realistic estimate of the sequence length that will be observed during model training.

## Contamination Audit

The dataset includes targeted overlap checks against selected Persian evaluation resources, including:

* ParsiNLU-MC
* PerMMLU

Potential overlaps are recorded through `qc_flags`.

---

# 🎯 Intended Use

This dataset is intended for research and development involving:

* Persian LLM fine-tuning
* Persian instruction tuning
* Persian conversational models
* Continued supervised fine-tuning
* Persian reasoning experiments
* Persian coding assistants
* Mathematics and reasoning training
* Multilingual capability preservation
* Qwen3 adaptation
* Chat-model research

The `fa` configuration is appropriate when Persian specialization is the main objective.

The `fa_replay` configuration is intended for experiments where Persian specialization is combined with an attempt to preserve general capabilities.

---

# ⚠️ Limitations

## Data provenance

A significant portion of the dataset originates from synthetic, translated, or automatically constructed sources.

Only a subset of the dataset is explicitly human-annotated.

## Factual accuracy

Some source datasets, especially synthetic QA data, may contain:

* Incorrect facts
* Hallucinated answers
* Outdated information
* Inconsistent reasoning

Additional filtering or verification may therefore be appropriate for applications requiring high factual reliability.

## Persian thinking data

Explicit native Persian thinking data is limited relative to the total dataset size.

The dataset does not aggressively oversample a small amount of Persian reasoning data, in order to avoid excessive repetition and preserve source diversity.

## Source licenses

This dataset is a **composite of multiple upstream datasets**.

The upstream datasets may have different licenses and usage restrictions.

Users are responsible for reviewing the license of the original source corresponding to the samples they use.

---

# 📜 License and Attribution

The combined dataset does not have a single unified upstream license that automatically applies to every sample.

Each record contains provenance information through fields such as:

```text
source
source_subset
```

Users should:

1. Identify the original source of the samples they intend to use.
2. Visit the corresponding upstream dataset repository.
3. Review its license and usage restrictions.
4. Follow any attribution or redistribution requirements.

### Commercial use

**Do not assume that the complete combined dataset is commercially usable.**

Some upstream datasets may have non-commercial or otherwise restrictive licenses.

For commercial applications, users should independently verify the licensing conditions of every source included in the subset they intend to use.

---

# 🇮🇷 خلاصه فارسی

**Persian SFT Master — 102K** یک دیتاست ترکیبی برای Supervised Fine-Tuning و Instruction Tuning مدل‌های زبانی با تمرکز بر زبان فارسی است.

این دیتاست شامل دو configuration است:

### `fa`

شامل **۸۴٬۶۱۲ نمونه** با تمرکز بر داده‌های فارسی.

### `fa_replay`

شامل **۱۰۱٬۹۱۴ نمونه**:

* ۸۴٬۶۱۲ نمونه فارسی
* ۱۷٬۳۰۲ نمونه English Replay

داده‌ها حوزه‌هایی مانند موارد زیر را پوشش می‌دهند:

* مکالمه
* Instruction Following
* پرسش و پاسخ
* دانش عمومی
* استدلال
* ریاضی
* برنامه‌نویسی
* Tool / Function Calling
* Text Generation
* Multi-turn Conversation
* Thinking / Chain-of-Thought

نسخه `fa_replay` برای سناریوهایی طراحی شده است که علاوه بر تقویت توانایی‌های فارسی، حفظ بخشی از قابلیت‌های عمومی مدل نیز اهمیت دارد.

---

# 🧠 داده‌های Thinking

در برخی منابع فارسی، reasoning در فیلد جداگانه `reasoning` ذخیره شده است.

در برخی داده‌های replay نیز reasoning مطابق فرمت اصلی منبع و به صورت inline، از جمله `<think>`، حفظ شده است.

**هنگام فاین‌تیون از chat template رسمی مدل هدف استفاده کنید و `<think>` را به صورت دستی به داده‌ها اضافه نکنید.**

---

# 📚 Citation

If you use this dataset in research or a public project, please cite this repository:

```bibtex
@misc{firouzi_persian_sft_master_2026,
  author       = {Amirali Firouzi},
  title        = {Persian SFT Master -- 102K},
  year         = {2026},
  publisher    = {Hugging Face},
  url          = {https://huggingface.co/datasets/amiralifirouzi/Persian-SFT-102K}
}
```

---

# 👤 Maintainer

**Amirali Firouzi**

* Hugging Face: `amiralifirouzi`
* GitHub: `AmiraliFirouzi`

---

# ⭐ Acknowledgements

This dataset is built from existing datasets created and released by their respective authors and contributors.

Please consult the original repositories and licenses of the source datasets before using or redistributing their data.

---

# 📌 Dataset Summary

| Property                | Value                        |
| ----------------------- | ---------------------------- |
| Dataset                 | Persian SFT Master           |
| `fa` samples            | **84,612**                   |
| `fa_replay` samples     | **101,914**                  |
| English replay          | **17,302**                   |
| Primary language        | Persian                      |
| Additional language     | English                      |
| Format                  | Chat / Messages              |
| Main purpose            | SFT / Instruction Tuning     |
| Model focus             | Qwen3 and other chat LLMs    |
| Multi-turn              | ✅                            |
| Thinking data           | ✅                            |
| Reasoning data          | ✅                            |
| Coding data             | ✅                            |
| Mathematics             | ✅                            |
| Tool / Function Calling | ✅                            |
| Exact deduplication     | ✅                            |
| Near-duplicate audit    | ✅                            |
| Contamination audit     | ✅                            |
| Token audit             | Qwen3 tokenizer              |
| License                 | Composite / source-dependent |
