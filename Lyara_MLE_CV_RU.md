# Ляра Максим Витальевич

ML / AI Systems Engineer | 3 года опыта в продакшене: мультиагентные LLM-системы, гибридный RAG, прогнозирование и оптимизация

Москва | [Telegram: @maxlyara1](https://t.me/maxlyara1) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Опыт работы

### ML / AI Systems Engineer | АО "Акрихин" | Март 2025 - настоящее время

- *AI-агенты и надежность платформы (152-ФЗ):* Вывел в прод **13 профильных AI-агентов** (FastAPI, LangGraph: генерация и правка PPTX/PDF с визуальной проверкой, двухшаговые сценарии с верификацией действий, CRM-ассистент). Внедрил каскад облачных LLM, деградацию за **10-15 с** вместо 5-мин зависаний, маскирование PII (152-ФЗ), **7 изолированных read-only контуров** ClickHouse, LLM-as-a-Judge и Kafka CDC.
- *Гибридный RAG и Text-to-SQL:* Построил поиск (Qdrant, BM25, Cross-Encoder) и AST-валидированный Text-to-SQL (sqlglot) по ~2 600 версиям производственных регламентов (225 тыс. фрагментов), 625 внутренним документам с OCR (Docling) и витринам отклонений: точность **98.5%**, фильтрованный поиск ускорен с 40-60 с до **0.12 с**.
- *Оптимизация страховых запасов:* Внедрил систему ежемесячного расчета нормативов по 195 препаратам (10 циклов: целочисленная оптимизация python-mip/CBC, калиброванный CatBoost, SHAP и Waterfall). На годовом ретротесте (2 081 решение) снизил **случаи дефектуры на 24%** (5.9% vs 7.7%) при **-15% стоимости запасов** ([Global CIO "Проект года 2026"](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Мониторинг розничных цен:* С нуля построил ежедневный сбор цен в 75 городах (58 аптечных сетей: прямые API, Playwright, витрины ClickHouse для 3 AI-агентов) и нормализовал 200+ склеенных дозировок и фасовок. Резервный LLM-парсинг строго при поломке селекторов верстки обеспечил **полноту рядов 97.8%**.

### ML Engineer | Mars L.L.C. | Декабрь 2023 - Декабрь 2024

- *Прогнозирование KPI и удержание B2B:* Разработал веб-сервис (CatBoost, Streamlit) прогнозирования временных рядов и расчета планов по 6 коммерческим KPI для полевых команд. Внедрил модель оттока розничных B2B-точек по геоданным и заказам (SHAP) и **снизил отток активной базы на 7%**.
- *Компьютерное зрение и NLP-каталог:* Дообучил детектор соблюдения выкладки и поддельных полевых фотоотчетов (PyTorch, EfficientNet-B3: F1 = 0.92, **+20% к соблюдению стандартов**). Внедрил модель BERT для извлечения структурированных атрибутов товаров из сырых наименований каталога.

## Проекты и исследования (R&D)

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (открытый код):* Движок смыслового поиска видеосцен с таймкодами (FastAPI, Qdrant) по речи (Whisper Turbo), тексту в кадре (EasyOCR) и описаниям кадров (BLIP). Маршрутизация модальностей и late fusion повысили **Hit@1 с 66% до 90%** к ASR-бейзлайну (Hit@3 = 96%).
- *Сборка MoE-моделей и MLX-инференс (Qwen4 / Apple Silicon):* Собрал гибридную Qwen4-35B-A3B без двойного квантования (45.4 ГБ, до 6 ГБ пик ОЗУ: 342 BF16-тензора, fp32 LoRA на 160 модулей, on-policy MTP K=3, GPU-маска логитов): **100% greedy-совпадение**, **+19% tok/s** на 35k (до 145 tok/s), 0/802 обрывов. Отдельно провел 3-фазную Top-64 KL дистилляцию 60M MTP-головы (512 MoE): **+21% tok/s** на 60k и -31 ГБ ОЗУ (SSD-оффлоад).

## Образование

- **Университет ИТМО** | Магистратура "Искусственный интеллект и поведенческая экономика" | 2026 - 2028  
  Победитель конкурса портфолио. НИР: "Агентное моделирование структуры производства медиапродукта с отслеживанием динамики общественного мнения потребителей в условиях регуляторных воздействий" ([репозиторий](https://github.com/maxlyara1/motion-picture-abm), [интерактивная схема](https://maxlyara1.github.io/motion-picture-abm/)).
- **РАНХиГС (Москва)** | Бакалавриат "Цифровая экономика" | 2022 - 2026  
  Призер индустриального хакатона RedLab по детекции аномалий во временных рядах (3 место).

## Навыки

- **LLM и AI-агенты:** Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), Evaluation (LLM-as-a-Judge), Speculative Decoding, Quantization, PII, Docling, EasyOCR, MLX, Qwen, DeepSeek, YandexGPT
- **Machine Learning и оптимизация:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Forecasting, Time Series, Optimization (python-mip / CBC), Optuna, SHAP, Computer Vision (YOLO, DINOv2)
- **Инфраструктура, MLOps и языки:** SQL, FastAPI, REST API, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Kafka (CDC), MinIO, Playwright, Docker, Linux, Git | Русский (родной), Английский (B2)
