# Maksim Lyara

Machine Learning Engineer | LLM Agents, RAG & Forecasting | 3 years in ML

Moscow, remote or hybrid | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | [+7 (911) 960-08-66](tel:+79119600866) | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Experience

### Machine Learning & AI Systems Engineer | Akrikhin | Mar 2025 - Present

- **Enterprise AI agents.** Shipped **13 agents** for sales, manufacturing and analytics. One turns sales data into PowerPoint presentations, edits slides to match company templates and checks layouts with a vision-language model. A CRM assistant helps field teams analyze visits and search 366 drug information leaflets.
- **Quality management.** Built hybrid search with Qdrant and BM25 across 2,600 versions of operating procedures. Each answer cites the current version. For quality incidents, combined retrieval over investigation reports with Text-to-SQL. The system answered **64 of 65** questions correctly on the incident test set.
- **Safety stock.** Automated monthly safety stock planning for about 190 SKUs using CatBoost trained on optimization model (MIP) outputs. In a 12-month backtest across 2,081 decisions, the model yielded **15% lower inventory value** and **24% fewer projected stockouts** than expert targets. [Global CIO case study](https://globalcio.ru/projectoftheyear/list/62050/)
- **Evaluation and reliability.** Benchmarked five LLMs on an in-house test set of standard operating procedures. Automated agent availability checks and LLM-as-a-Judge evaluations in Airflow. Streamed events through Kafka to ClickHouse to track failures and token use. Added personal data redaction to the company chat.
- **Price intelligence.** Built daily price tracking across **75 cities**. Matched products by dosage and pack size to prevent false price spikes when packaging changed. Delivered daily reports across 20 sources.

### Data Scientist | Mars | Nov 2023 - Dec 2024

- Built an internal Python and Streamlit web service from scratch to calculate monthly targets across 6 commercial KPIs for field sales teams. Developed linear models estimating execution effort per KPI gain and the sales impact of KPI shifts.

## Selected projects

- **Multimodal Video-RAG.** Built timestamped search across speech, on-screen text and visual captions. On 50 queries over 31 videos, video-level Hit@1 reached **76%** with all three channels, up from **66%** with speech alone. With preset channels per query, Hit@1 was **90%**. [Code](https://github.com/maxlyara1/multimodal-video-search) | [Benchmark](https://github.com/maxlyara1/multimodal-video-search/blob/main/benchmark_results.md)
- **Local LLM Inference & Speculative Decoding (MLX, Apple Silicon).** Trained a 60M MTP head (Top-64 KL self-distillation on a frozen Qwen3.8-Flash-Next MoE) for Russian agentic sessions: across 290 runs (~60k context), draft acceptance rose from 61% to **73.6%**, throughput grew by **21%**, and prefix-cache reuse reached **97-99%**. Assembled Qwen4-35B-A3B from 4 checkpoints, including an on-policy MTP head, in one quantization pass: decode rose from **111.6 to 128.4 tok/s**. Contributed a draft KV-cache position fix for Mistral 5 Nano to an open-source MTP inference project, shipped in stable release v3.2.1. [Release](https://github.com/youssofal/MTPLX/releases/tag/v3.2.1) | [Commit](https://github.com/youssofal/MTPLX/commit/c427279f2a48cf291dc2bd1d199e4963f312218e)

## Education

### ITMO University | Master's program in Artificial Intelligence & Behavioral Economics | 2026 - 2028

Winner of the ITMO portfolio competition. Research project - "Agent-Based Modeling of Media Production and Changes in Consumer Opinion under Regulatory Intervention". [Code](https://github.com/maxlyara1/motion-picture-abm) | [Interactive diagram](https://maxlyara1.github.io/motion-picture-abm/)

### RANEPA, Moscow | Bachelor's degree in Digital Economics | 2022 - 2026

Third place in the RedLab industrial hackathon for detecting anomalies in time-series data. [Certificate](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)

## Skills

- **LLMs & search.** LangGraph, MCP, RAG, Qdrant, BM25, reranking, Text-to-SQL, MLX, LoRA
- **ML & optimization.** Python, PyTorch, CatBoost, scikit-learn, pandas, time series, python-mip
- **Data & infrastructure.** SQL, PostgreSQL, ClickHouse, Airflow, Kafka, FastAPI, Docker, Linux
- **Languages.** English (B2), Russian (native)
