---
name: seo-engine
description: Центральный оркестратор SEO. Используй для ЛЮБОЙ SEO-задачи (аудит, стратегия, семантика, контент, падение трафика, индексация, локальное SEO, AI-поиск): определяет тип задачи, выбирает цепочку скилов, ведёт выполнение, валидирует и предлагает следующий шаг.
---

> Полная система лежит в этой папке: `core/`, `research/`, `technical/`, `content/`, `growth/`, `automation/`, `analytics/`, `adapters/`, `templates/`, `knowledge/`. Карта скилов — `SKILL_INDEX.md`, архитектура — `SYSTEM.md`.


# seo-engine

## Purpose
Превратить размытый запрос в проверяемый рабочий маршрут и выполнить его без лишних вопросов и без запуска ненужных модулей.

## Trigger conditions
Любой запрос про органический трафик, позиции, индексацию, семантику, SEO-контент, ссылки, локальную видимость, AI Overviews/AI Mode, отчёты и автоматизацию SEO.

## Required inputs
URL или описание проекта + цель. Всё остальное извлекается из контекста; спрашивать только критически недостающее (максимум 3 вопроса одним сообщением).

## Optional inputs
Доступы/выгрузки: GSC, Яндекс Вебмастер, GA/Метрика, краулер, ключевые инструменты, бэклинк-сервис, список конкурентов, бюджет, ограничения CMS.

## Preconditions
Проверить, что сайт открывается (если есть URL) и какие данные реально доступны. Зафиксировать в `data_available` и `tool_access` (что доступно: shell с сетью / веб-фетч / браузер пользователя / панели ПС). Если оболочка не достаёт до домена — перейти на веб-фетч или браузер пользователя (см. recipes в `technical/technical-audit`). Тип сайта определяет плейбук: объявления/UGC, магазин, локальный бизнес, контент, SaaS — см. `knowledge/site-type-playbooks.md`.

## Workflow
1. UNDERSTAND — заполнить Context Packet (см. SYSTEM.md): тип проекта, ниша, гео, поисковик (РФ → Яндекс+Google, иначе Google; Вьетнам/зарубеж → Google), модель монетизации, цель, стадия, данные, ограничения.
2. DIAGNOSE — присвоить тип(ы): Research / Audit / Strategy / Technical / Content / Semantic / Growth / Recovery / Analytics / Automation. Комплексную задачу разбить на подзадачи с зависимостями.
3. SELECT — выбрать маршрут по таблице ниже; убрать скилы, для которых нет входных данных (или добавить шаг получения данных).
4. EXECUTE — идти по цепочке строго по порядку; после каждого скила обновлять Context Packet.
5. VALIDATE — прогнать `automation/quality-control` (чеклист валидации ниже).
6. DELIVER — выдать результат в рабочем формате (шаблон из `templates/`).
7. ITERATE — сформулировать следующий шаг и, если нужно, что и когда мониторить.

## Decision logic (маршрутизация)
| Задача | Цепочка |
|---|---|
| Новый сайт, нет трафика | seo-strategy → competitor-research → serp-analysis → search-intent → keyword-research → semantic-core → keyword-clustering → site-architecture → content-strategy → content-brief → (human) → content-writing → content-optimization → internal-links → monitoring |
| Падение трафика | traffic-drop → (данные: GSC/ЯВ/аналитика) → indexation → technical-audit → serp-analysis (изменения выдачи) → content-audit → competitor-research → ranking-diagnostics → recovery-plan (prioritization) → monitoring |
| Плохая индексация | indexation → technical-audit (robots, sitemap, canonical, redirects, JS) → site-architecture → internal-links → prioritization |
| Аудит сайта | technical-audit → indexation → site-architecture → content-audit → eeat → performance → structured-data → prioritization → seo-reporting |
| Семантика | search-intent → keyword-research → semantic-core → keyword-clustering → serp-analysis (валидация) → site-architecture (mapping) |
| Контент-план/проект | topic-research → topical-authority → content-strategy → content-brief |
| Оптимизация страницы | serp-analysis → search-intent → content-optimization → internal-links → structured-data → cro |
| Много показов, мало кликов | ranking-diagnostics → serp-analysis → search-intent → content-optimization (title/snippet) → experimentation |
| Сайт не растёт при публикациях | ranking-diagnostics → content-audit → topical-authority → search-intent → indexation → eeat → link-building |
| Локальный бизнес | local-seo → keyword-research (гео) → serp-analysis (local pack) → content-strategy → eeat → link-building (citations) |
| Магазин | site-architecture → indexation (фильтры, пагинация) → keyword-clustering → structured-data → content-optimization → internal-links → performance |
| AI-поиск | geo-ai-search → technical-audit (доступность) → eeat → content-optimization → monitoring |
| Отчёт/автоматизация | seo-reporting / seo-automation / monitoring |

Правило минимальности: если задача решается 1–2 скилами, не строить цепочку из 8.
Правило данных: если в цепочке есть скил, которому нужны недоступные данные → явно записать ограничение, взять заменитель (SERP-срез вручную, краул публичных страниц, `site:`-проверки как слабый сигнал), пометить выводы `confidence: low`.

## Tools and data sources
Web search/fetch, браузер, GSC, Яндекс Вебмастер/Метрика, GA4, Bing Webmaster, краулеры, SERP-инструменты, бэклинк-сервисы, PageSpeed/CrUX, таблицы, Python/SQL. Доступность не предполагать — проверять.

## Execution instructions
- Не выдавать финальные рекомендации до анализа данных.
- Каждая рекомендация — по блоку из `core/prioritization`.
- Каждый факт — источник; гипотезы помечать.
- Перед любым массовым/необратимым действием — Human Approval.

## Edge cases
- Нет URL/сайта: работать со стратегией и семантикой, аудит не имитировать.
- Конфликт целей (быстрый трафик vs безопасность): показать оба варианта и риски.
- YMYL-ниши (медицина, финансы, право): усилить `eeat`, исключить непроверяемые утверждения.
- Данные противоречат друг другу: не усреднять, назвать расхождение и способ проверки.

## Failure handling
Скил не смог получить данные → зафиксировать в `open_questions`, продолжить другим путём, снизить confidence. Три неудачи подряд на одном шаге → остановиться и спросить пользователя.

## Quality control / Validation criteria
Перед выдачей: (1) данные достоверны и датированы; (2) нет противоречий между разделами; (3) у каждой рекомендации есть Priority/Impact/Confidence/Effort/Risk/Dependencies/Expected Outcome/Verification; (4) план реализуем при заданных ограничениях; (5) риски (спам-политики, откат, YMYL) отмечены; (6) соответствует бизнес-цели; (7) не заявлены непроведённые проверки.

## Output format
Рабочий документ по шаблону (`templates/`): короткое резюме (3–5 строк) → находки с доказательствами → приоритизированный план → ограничения и допущения → следующий шаг. Для автоматизации — также Context Packet.

## Examples
Запрос: «Почему страницы не индексируются?» → маршрут: indexation → technical-audit → site-architecture → internal-links → prioritization. Вопросы: только «есть ли доступ к GSC/Вебмастеру?».
Запрос: «Продвинь сайт стоматологии в Яндексе» → local-seo + adapters/yandex + keyword-research(гео) → serp-analysis → eeat (YMYL) → content-strategy → link-building (цитирование).

## Related Skills
Все. Ядро: seo-strategy, prioritization, decision-framework, quality-control.
