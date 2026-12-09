# Ляра Максим Витальевич

ML / AI Systems Engineer | 3 года в продакшене: промышленные AI-агенты, мультимодальный RAG, прогнозирование и оптимизация

Москва | [Telegram: @maxlyara1](https://t.me/maxlyara1) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Опыт работы

### ML / AI Systems Engineer | АО "Акрихин" | Март 2025 - настоящее время

- *Корпоративные AI-агенты:* Вывел в прод **13 профильных AI-агентов** для продаж, производства и аналитики (FastAPI, LangGraph, MCP). Ключевые - агент сборки и прямой правки презентаций PPTX/PDF/HTML по живым продажам из ClickHouse с VLM-самоаудитом слайдов (готовые презентации без ручных правок шли на корпоративные вебинары и обучение) и встроенный в полевую CRM помощник по 366 инструкциям препаратов (**0.92 recall@8**), аналитике визитов и выгрузке отчетов.
- *AI-система завода и качества (4 агента):* Построил гибридный поиск (Qdrant, BM25, Cross-Encoder) и AST Text-to-SQL (sqlglot) по ~2 600 версиям регламентов (225 тыс. фрагментов), 625 сканам документов (Docling, EasyOCR) и витринам отклонений: точность **98.5%** на контрольной выборке, фильтрованный поиск ускорен с 40-60 с до **0.12 с**.
- *Эффект AI-платформы и бенчмарки моделей:* Запустил real-time аналитику экономии времени сотрудников от AI-платформы (Kafka CDC, ClickHouse, DataLens, еженедельные LLM-автоинсайты, мониторинг **LLM-as-a-Judge**) и провел воспроизводимые бенчмарки **5 корпоративных LLM** на базе регламентов и **9 моделей ASR**.
- *Оптимизация страховых запасов:* Запустил автономный ежемесячный расчет нормативов по 195 препаратам в Airflow (10 циклов: python-mip/CBC, калиброванный CatBoost, SHAP-объяснимость), защитил методологию перед CFO под регулярное планирование 2027 года: **-24% случаев дефектуры** (5.9% vs 7.7%) при **-15% стоимости запасов** на 2 081 решении ([Global CIO "Проект года 2026"](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Ценовая аналитика фармрозницы:* С нуля построил ежедневный сбор цен в 75 городах с охватом 58 аптечных сетей (нормализация 200+ дозировок, полнота **97.8%**), автоматические сводки по 20 площадкам и витрины ClickHouse для 3 AI-агентов.

### ML Engineer | Mars L.L.C. | Декабрь 2023 - Декабрь 2024

- *Прогнозирование KPI и удержание B2B:* Разработал веб-сервис (CatBoost, Streamlit) прогноза рядов и планов по 6 коммерческим KPI полевых команд. Внедрил модель оттока B2B-точек по геоданным и заказам (SHAP) и **снизил отток активной базы на 7%**.
- *Компьютерное зрение и NLP-каталог:* Дообучил детектор контроля выкладки и поддельных фотоотчетов (PyTorch, EfficientNet-B3, F1 = 0.92) - доля корректной выкладки в точках выросла на **20%**. Внедрил BERT для извлечения атрибутов товаров из сырых названий каталога.

## Проекты и исследования (R&D)

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (открытый код):* Движок смыслового поиска видеосцен с таймкодами (FastAPI, Qdrant) по речи (Whisper Turbo), тексту в кадре (EasyOCR) и описаниям кадров (BLIP). Маршрутизация модальностей и late fusion повысили **Hit@1 с 66% до 90%** к ASR-бейзлайну (Hit@3 = 96%).
- *Оптимизация и слияние LLM (Qwen4-35B-A3B, MLX):* Собрал мультимодальную MoE-модель из **4 open-weights моделей** (послойное слияние весов, LoRA и MTP-голова спекулятивного декодирования) с квантованием в один проход без потери качества Vision и кода. Провел A/B-отбор среди 10+ сборок и доработал MLX-рантайм под длинные агентные сессии: ускорил генерацию на **+15-31%** (до **145 tok/s**), убрал генерацию иероглифов и обрывы tool-вызовов.

## Образование

- **Университет ИТМО** | Магистратура "Искусственный интеллект и поведенческая экономика" | 2026 - 2028  
  Победитель конкурса портфолио. НИР: "Агентное моделирование структуры производства медиапродукта с отслеживанием динамики общественного мнения потребителей в условиях регуляторных воздействий" ([репозиторий](https://github.com/maxlyara1/motion-picture-abm), [интерактивная схема](https://maxlyara1.github.io/motion-picture-abm/)).
- **РАНХиГС (Москва)** | Бакалавриат "Цифровая экономика" | 2022 - 2026  
  Призер индустриального хакатона RedLab по детекции аномалий во временных рядах ([3 место, сертификат](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)).

## Навыки

- **LLM и AI-агенты:** Large Language Models (LLM), VLM, Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), Evaluation (LLM-as-a-Judge), Speculative Decoding, Quantization, PII, Docling, EasyOCR, MLX, Qwen, DeepSeek, YandexGPT
- **Machine Learning и оптимизация:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Forecasting, Time Series, Optimization (python-mip / CBC), Optuna, SHAP, Computer Vision (YOLO, DINOv2)
- **Инфраструктура, MLOps и языки:** SQL, FastAPI, REST API, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Kafka (CDC), DataLens, MinIO, Docker, Linux, Git | Русский (родной), Английский (B2)
