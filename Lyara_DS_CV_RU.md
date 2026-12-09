# Ляра Максим Витальевич

**Data Scientist / ML Engineer | 3 года опыта в продакшене: прогнозирование спроса, оптимизация, временные ряды и AI-системы**

Москва | [Telegram: @maxlyara1](https://t.me/maxlyara1) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Опыт работы

### Data Scientist / ML Engineer | АО "Акрихин" | Март 2025 - настоящее время
- *Оптимизация страховых запасов:* Внедрил систему ежемесячного расчета нормативов по 195 препаратам (10 циклов: целочисленная оптимизация python-mip/CBC, калиброванный CatBoost, SHAP и Waterfall). На годовом ретротесте (2 081 решение) снизил **случаи дефектуры на 24%** (5.9% vs 7.7%) при **-15% стоимости запасов** ([Global CIO "Проект года 2026"](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Мониторинг розничных цен:* С нуля построил ежедневный сбор цен в 75 городах (58 аптечных сетей: прямые API, Playwright, витрины ClickHouse для 3 AI-агентов) и нормализовал 200+ склеенных дозировок и фасовок. Резервный LLM-парсинг строго при поломке селекторов обеспечил **полноту рядов 97.8%**.
- *Гибридный RAG и Text-to-SQL:* Построил поиск (Qdrant, BM25, Cross-Encoder) и AST-валидированный Text-to-SQL (sqlglot) по ~2 600 версиям производственных регламентов (225 тыс. фрагментов), 625 внутренним документам с OCR (Docling) и витринам отклонений: точность **98.5%**, фильтрованный поиск ускорен с 40-60 с до **0.12 с**.
- *AI-агенты и надежность платформы (152-ФЗ):* Вывел в прод **13 профильных AI-агентов** (FastAPI, LangGraph: генерация PPTX/PDF с визуальной проверкой, двухшаговые сценарии с верификацией действий, CRM-ассистент). Внедрил каскад облачных LLM, деградацию за 10-15 с (вместо 5-мин зависаний), маскирование PII (152-ФЗ), **7 изолированных read-only контуров** ClickHouse, LLM-as-a-Judge и Kafka CDC.

### Data Scientist / ML Engineer | Mars L.L.C. | Декабрь 2023 - Декабрь 2024
- *Прогнозирование KPI и удержание B2B:* Разработал веб-сервис (CatBoost, Streamlit) прогнозирования временных рядов и расчета планов по 6 коммерческим KPI для полевых команд. Внедрил модель оттока розничных B2B-точек по геоданным и заказам (SHAP) и **снизил отток активной базы на 7%**.
- *Компьютерное зрение и NLP-каталог:* Дообучил детектор соблюдения выкладки и поддельных полевых фотоотчетов (PyTorch, EfficientNet-B3: F1 = 0.92, **+20% к соблюдению стандартов**). Внедрил модель BERT для извлечения структурированных атрибутов товаров из сырых наименований каталога.

## Проекты и исследования (R&D)
- *Хирургическая сборка и MLX-инференс Qwen4-35B-A3B:* Собрал гибридную модель (45.4 ГБ, 0 тензоров <6-bit, до 6 ГБ пик ОЗУ через CoW/Range): заменил 342 BF16-тензора, объединил fp32 LoRA (160 модулей) без двойного квантования и привил on-policy MTP-голову (K=3). В контрольном A/B: **100% побайтовое совпадение** при greedy, **+19% tok/s** на 35k tool-use контексте (до 145 tok/s) и 0/802 тихих обрывов.
- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (открытый код):* Движок смыслового поиска видеосцен с таймкодами (FastAPI, Qdrant) по речи (Whisper Turbo), тексту в кадре (EasyOCR) и описаниям кадров (BLIP). Маршрутизация модальностей и late fusion повысили **Hit@1 с 66% до 90%** к ASR-бейзлайну (Hit@3 = 96%).

## Образование
- **Университет ИТМО** | Магистратура "Искусственный интеллект и поведенческая экономика" | 2026 - 2028
  Победитель конкурса портфолио. НИР: "Агентное моделирование структуры производства медиапродукта с отслеживанием динамики общественного мнения потребителей в условиях регуляторных воздействий" ([репозиторий](https://github.com/maxlyara1/motion-picture-abm), [интерактивная схема](https://maxlyara1.github.io/motion-picture-abm/)).
- **РАНХиГС (Москва)** | Бакалавриат "Цифровая экономика" | 2022 - 2026
  Призер индустриального хакатона RedLab по детекции аномалий во временных рядах (3 место).

## Навыки
- **Machine Learning и оптимизация:** Python, Machine Learning, Forecasting, Time Series, Optimization (python-mip/CBC), CatBoost, LightGBM, scikit-learn, pandas, NumPy, Calibration, Optuna, SHAP, Deep Learning, PyTorch, Computer Vision (YOLO, DINOv2)
- **NLP, LLM и поиск:** Natural Language Processing (NLP), Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL, Evaluation (LLM-as-a-Judge), PII, BERT, Docling, MLX, Quantization, Speculative Decoding
- **Инфраструктура, MLOps и языки:** SQL, ClickHouse, DuckDB, PostgreSQL, Airflow 3, ETL, MLOps, FastAPI, REST API, Kafka (CDC), DataLens, Docker, Linux, Git | Русский (родной), Английский (B2)
