# Ляра Максим Витальевич

ML / AI Systems Engineer | 3 года опыта в продакшене: мультиагентные LLM-системы, гибридный RAG, прогнозирование и оптимизация

Москва | [Telegram: @maxlyara1](https://t.me/maxlyara1) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Опыт работы

### ML / AI Systems Engineer | АО "Акрихин" | Март 2025 - настоящее время

- *Корпоративные AI-агенты (152-ФЗ):* Вывел в прод **13 профильных AI-агентов** (FastAPI, LangGraph, MCP): генерация и правка презентаций PPTX/PDF по данным продаж с визуальной проверкой слайдов, двухшаговые сценарии с верификацией действий, CRM-ассистент. Построил контур контроля и безопасности: автоматическая оценка качества (**LLM-as-a-Judge**), аналитика через Kafka CDC в ClickHouse, кэширование префикса промптов, маскирование PII (152-ФЗ) и read-only изоляция доступов к БД.
- *Гибридный RAG и Text-to-SQL:* Построил поиск (Qdrant, BM25, Cross-Encoder) и AST-валидированный Text-to-SQL (sqlglot) по ~2 600 версиям производственных регламентов (225 тыс. фрагментов), 625 внутренним документам с OCR (Docling) и витринам отклонений: точность **98.5%**, фильтрованный поиск ускорен с 40-60 с до **0.12 с**.
- *Оптимизация страховых запасов:* Внедрил систему ежемесячного расчета нормативов по 195 препаратам (10 циклов: целочисленная оптимизация python-mip/CBC, калиброванный CatBoost и SHAP). На годовом ретротесте (2 081 решение) снизил **случаи дефектуры на 24%** (5.9% vs 7.7%) при **-15% стоимости запасов** ([Global CIO "Проект года 2026"](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Мониторинг розничных цен:* С нуля построил ежедневный сбор цен в 75 городах (58 аптечных сетей: прямые API, Playwright, витрины ClickHouse для 3 AI-агентов) и нормализовал 200+ склеенных дозировок и фасовок. Резервный LLM-парсинг строго при смене верстки обеспечил **полноту рядов 97.8%**.

### ML Engineer | Mars L.L.C. | Декабрь 2023 - Декабрь 2024

- *Прогнозирование KPI и удержание B2B:* Разработал веб-сервис (CatBoost, Streamlit) прогнозирования временных рядов и расчета планов по 6 коммерческим KPI для полевых команд. Внедрил модель оттока розничных B2B-точек по геоданным и заказам (SHAP) и **снизил отток активной базы на 7%**.
- *Компьютерное зрение и NLP-каталог:* Дообучил детектор соблюдения выкладки и поддельных полевых фотоотчетов (PyTorch, EfficientNet-B3: F1 = 0.92, **+20% к соблюдению стандартов**). Внедрил модель BERT для извлечения структурированных атрибутов товаров из сырых наименований каталога.

## Проекты и исследования (R&D)

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (открытый код):* Движок смыслового поиска видеосцен с таймкодами (FastAPI, Qdrant) по речи (Whisper Turbo), тексту в кадре (EasyOCR) и описаниям кадров (BLIP). Маршрутизация модальностей и late fusion повысили **Hit@1 с 66% до 90%** к ASR-бейзлайну (Hit@3 = 96%).
- *Хирургическая сборка мультимодальной LLM (Qwen4-35B-A3B, MLX):* Склеил единую MoE-модель из **4 open-weights моделей** на уровне тензоров: оставил стоковые Vision и lm_head нетронутыми, перенес целевые слои внимания и экспертов, объединил LoRA в BF16 без двойного квантования и привил откалиброванную MTP-голову. Отбор **10+ кандидатов** по A/B (код, tool-вызовы, Vision) и патчи MLX-движка (GPU-маска логитов, антизацикливание только в рассуждении) сохранили Vision и код, убрали CJK-утечки и ускорили декод на **+15-31%** (до **145 tok/s**).

## Образование

- **Университет ИТМО** | Магистратура "Искусственный интеллект и поведенческая экономика" | 2026 - 2028  
  Победитель конкурса портфолио. НИР: "Агентное моделирование структуры производства медиапродукта с отслеживанием динамики общественного мнения потребителей в условиях регуляторных воздействий" ([репозиторий](https://github.com/maxlyara1/motion-picture-abm), [интерактивная схема](https://maxlyara1.github.io/motion-picture-abm/)).
- **РАНХиГС (Москва)** | Бакалавриат "Цифровая экономика" | 2022 - 2026  
  Призер индустриального хакатона RedLab по детекции аномалий во временных рядах ([3 место, сертификат](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)).

## Навыки

- **LLM и AI-агенты:** Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), Evaluation (LLM-as-a-Judge), Speculative Decoding, Quantization, PII, Docling, EasyOCR, MLX, Qwen, DeepSeek, YandexGPT
- **Machine Learning и оптимизация:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Forecasting, Time Series, Optimization (python-mip / CBC), Optuna, SHAP, Computer Vision (YOLO, DINOv2)
- **Инфраструктура, MLOps и языки:** SQL, FastAPI, REST API, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Kafka (CDC), MinIO, Playwright, Docker, Linux, Git | Русский (родной), Английский (B2)
