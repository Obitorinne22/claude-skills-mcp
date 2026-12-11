# SYSTEM — архитектура SEO Engine

## Принцип
Один оркестратор (`core/seo-engine`) принимает задачу, классифицирует её, строит маршрут из специализированных скилов, передаёт между ними контекст, валидирует результат и предлагает следующий шаг. Скилы не запускаются «все подряд».

## Слои и папки
| Слой | Папка | Скилы |
|---|---|---|
| 1 Core / Intelligence | `core/` | seo-engine, seo-strategy, prioritization, decision-framework |
| 2 Research & Data | `research/` | keyword-research, semantic-core, keyword-clustering, search-intent, serp-analysis, competitor-research, topic-research |
| 3 Technical | `technical/` | technical-audit (включает crawl, robots, sitemap, canonical, redirects, JS SEO, mobile), indexation, site-architecture, internal-links, structured-data, performance |
| 4 Content | `content/` | content-strategy, topical-authority, content-brief, content-writing, content-optimization, content-audit, content-refresh |
| 5 Growth & Authority | `growth/` | link-building (включая off-page), digital-pr, local-seo, eeat, cro, geo-ai-search |
| 6 Automation & Control | `automation/`, `analytics/` | seo-automation, programmatic-seo, monitoring, quality-control, seo-reporting, ranking-diagnostics, traffic-drop, experimentation |
| Адаптеры | `adapters/` | google, yandex, bing, local-search, ai-search |

Отличия от предложенной в ТЗ структуры (осознанные): `search-intelligence` влит в `research/` (serp-analysis + search-intent + competitor-research), `crawl-analysis` и `js-seo` — разделы `technical-audit`, `off-page` — раздел `link-building`, отдельная папка `adapters/` вместо смешивания движков в одних файлах.

## Протокол передачи контекста (Context Packet)
Каждый скил принимает и возвращает «пакет контекста» в формате:

```
context:
  project: {url, niche, geo, language, business_model, goals, stage}
  engines: [google|yandex|bing|ai]
  data_available: {gsc, ga, ywm, crawl, keyword_tool, backlink_tool, none}
  tool_access: {shell_network, web_fetch, user_browser, search_panels}
  constraints: {budget, dev_access, cms, deadlines, legal}
  findings: [{id, claim, evidence, source, confidence: high|med|low, type: fact|hypothesis}]
  decisions: [{id, what, why, alternatives_rejected}]
  open_questions: []
  artifacts: [paths/names of produced outputs]
  next: [skill names]
```

Правила: факт без источника помечается `hypothesis`; скил не перезаписывает чужие findings, а добавляет свои; противоречия фиксируются в `open_questions`.

## Human Approval Gates (обязательные)
Человек подтверждает: массовые изменения на сайте (>20 URL), правки robots.txt/canonical/редиректов на проде, удаление или объединение страниц, disavow, закупка ссылок, публикация контента, любые необратимые действия, любые расходы.

## Эпистемические правила
1. Не выдумывать метрики, позиции, объёмы спроса. Нет данных — писать «данных нет» и указывать, как получить.
2. Не симулировать результаты аудита, если сайт не открыт и не проанализирован.
3. Различать факт / гипотезу / допущение.
4. Нестабильные утверждения (алгоритмы, пороги, политики) сверять с официальной документацией; дата проверки — в `knowledge/references.md`.
5. Не обещать позиции и сроки.

## Контроль качества
Критерии оценки скилов: Depth, Practicality, Accuracy, Decision Logic, Reproducibility, Automation Readiness, Tool Independence, Output Quality, Risk Awareness, Integration. Оценка — в `automation/quality-control/SKILL.md`, результаты тестов — в `TESTS.md`.
