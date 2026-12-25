# Maksim Lyara

Machine Learning Engineer | LLM Agents, RAG & Forecasting | 3 years in ML

Moscow, remote or hybrid | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | [+7 (911) 960-08-66](tel:+79119600866) | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Experience

### Machine Learning & AI Systems Engineer | Akrikhin | Mar 2025 - Present

- **Enterprise AI.** Shipped **13 AI agents** for sales, manufacturing and analytics. One turns sales data into PowerPoint presentations, edits slides to match company templates and checks layouts with a vision-language model. A CRM assistant helps field teams analyze visits and search 366 drug information leaflets.
- **Quality management.** Built hybrid search with Qdrant and BM25 across 2,600 versions of operating procedures. Each answer cites the current version. For quality incidents, combined retrieval over investigation reports with Text-to-SQL. The system answered **64 of 65** questions correctly on the incident test set.
- **Safety stock.** Automated monthly safety stock planning for about 190 SKUs using CatBoost trained on optimization model outputs. In a 12-month backtest across 2,081 decisions, the model yielded **15% lower inventory value** and **24% fewer projected stockouts** than expert targets. [Global CIO case study](https://globalcio.ru/projectoftheyear/list/62050/)
- **Evaluation and reliability.** Benchmarked five LLMs on an in-house test set of standard operating procedures. Automated agent availability checks and LLM-as-a-Judge evaluations in Airflow. Streamed events through Kafka to ClickHouse to track failures and token use. Added personal data redaction to the company chat.
- **Price intelligence.** Built daily price tracking across **75 cities**. Matched products by dosage and pack size to prevent false price spikes when packaging changed. Delivered daily reports across 20 sources.

### Data Scientist | Mars | Nov 2023 - Dec 2024

- Built an internal Python and Streamlit web service from scratch to calculate monthly targets across 6 commercial KPIs for field sales teams. Developed linear models estimating execution effort per KPI gain and the sales impact of KPI shifts.

## Selected projects

- **Multimodal Video-RAG.** Built timestamped search across speech, on-screen text and visual captions. On 50 queries over 31 videos, video-level Hit@1 reached **76%** with all three channels, up from **66%** with speech alone. With preset channels per query, Hit@1 was **90%**. [Code](https://github.com/maxlyara1/multimodal-video-search) | [Benchmark](https://github.com/maxlyara1/multimodal-video-search/blob/main/benchmark_results.md)
- **Local LLM Inference & Speculative Decoding (MLX, Apple Silicon).** Trained a 60M speculative-decoding MTP head via offline Top-64 KL self-distillation over a frozen 512-expert Qwen3.8-Flash-Next MoE for Russian agentic sessions: across 290 multi-turn runs (~60k context), first-token draft acceptance rose from 61% to **73.6%**, end-to-end throughput grew by **21%**, and a GPU logit mask eliminated CJK token leaks. Built streaming SSD offload for 51B embeddings (**-31 GB RAM**) with a hot-row L1 cache and raised hybrid KV/GDN prefix-cache reuse to **97-99%**. Separately assembled Qwen4-35B-A3B from 4 checkpoints in a single quantization pass (fewer false refusals, BF16 style LoRA to cut AI clichés, intact Vision, and an on-policy MTP head): raised decode speed from **111.6 to 128.4 tok/s** with 100% greedy parity.

## Education

### ITMO University | Master's program in Artificial Intelligence & Behavioral Economics | 2026 - 2028

Winner of the ITMO portfolio competition. Research project - "Agent-Based Modeling of Media Production and Changes in Consumer Opinion under Regulatory Intervention". [Code](https://github.com/maxlyara1/motion-picture-abm) | [Interactive diagram](https://maxlyara1.github.io/motion-picture-abm/)

### RANEPA, Moscow | Bachelor's degree in Digital Economics | 2022 - 2026

Third place in the RedLab industrial hackathon for detecting anomalies in time-series data. [Certificate](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)

## Skills

- **LLMs & search.** LangGraph, MCP, RAG, Qdrant, BM25, reranking, Text-to-SQL, MLX
- **ML & optimization.** Python, PyTorch, CatBoost, scikit-learn, pandas, time series, python-mip
- **Data & infrastructure.** SQL, PostgreSQL, ClickHouse, Airflow, Kafka, FastAPI, Docker, Linux
- **Languages.** English (B2), Russian (native)
