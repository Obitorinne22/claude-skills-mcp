# SKILL_ROUTER

Маршрутизация реализована в `core/seo-engine/SKILL.md` (таблица цепочек). Ниже — быстрый индекс «задача → точка входа».

| Формулировка задачи | Точка входа | Далее |
|---|---|---|
| «почему упал трафик» | analytics/traffic-drop | indexation, technical-audit, serp-analysis, content-audit, competitor-research |
| «не индексируются страницы» | technical/indexation | technical-audit, site-architecture, internal-links |
| «сделай аудит» | technical/technical-audit | indexation, content-audit, eeat, performance, structured-data |
| «собери семантику» | research/keyword-research | search-intent, semantic-core, keyword-clustering, serp-analysis |
| «SEO-стратегия» | core/seo-strategy | competitor-research, serp-analysis, content-strategy |
| «контент-план» | content/content-strategy | topic-research, topical-authority, content-brief |
| «оптимизируй страницу» | content/content-optimization | serp-analysis, search-intent, internal-links |
| «мало кликов» | analytics/ranking-diagnostics | serp-analysis, content-optimization, experimentation |
| «сайт не растёт» | analytics/ranking-diagnostics | content-audit, topical-authority, eeat, link-building |
| «локальное продвижение» | growth/local-seo | adapters/local-search, eeat, link-building |
| «интернет-магазин» | technical/site-architecture | indexation, keyword-clustering, structured-data |
| «AI Overviews/AI-поиск» | growth/geo-ai-search | technical-audit, eeat, content-optimization |
| «ссылки/PR» | growth/link-building | digital-pr, eeat |
| «автоматизируй/мониторинг» | automation/seo-automation | monitoring, quality-control |
| «массовые страницы» | automation/programmatic-seo | quality-control, indexation |
| «отчёт» | analytics/seo-reporting | monitoring |

Правила: (1) не запускать все скилы; (2) данные недоступны → зафиксировать ограничение и взять заменитель; (3) перед выдачей — `automation/quality-control`; (4) рискованные шаги — Human Approval.
