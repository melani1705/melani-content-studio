# Melani Content Studio

**Author: Svetlana Ibadova (Светлана Ибадова)**

Independent AI-assisted content production system.

Независимый проект для создания контента с помощью ИИ: от сценария и раскадровки до автоматизированного монтажа и аналитики.

**Статус:** стартовая версия 0.1. Есть собственный конвейер планирования: черновик сцены, контроль идентичности персонажа, очередь производства, проверка прав, журнал подтверждений, отчет. Реальный видеорендер и внешние интеграции пока не подключены. Не называйте тестовые планы готовыми видео.

## Начать

- Codex: откройте эту папку, агент прочитает `AGENTS.md`.
- Claude Code: откройте эту папку, агент прочитает `CLAUDE.md`.
- Оба агента начинают с `instructions/course/setup.md`. Первый запуск без токенов и платных запросов.
- Руководство по реализации: `docs/ARCHITECTURE.md`, `docs/WORKFLOW.md`, `docs/ACCEPTANCE.md`, `docs/SOURCES.md`.

Если Python 3.11+ уже установлен:
```powershell
python -m melani_studio plan examples/demo_project.json --out work/demo
python -m unittest discover -s tests -v
```
Команды не используют интернет, аккаунты или оплачиваемые сервисы. `work/demo/plan.json` — план производства, а не готовое видео.

Copyright © 2026 Svetlana Ibadova. All rights reserved. Third-party tools and models have their own licenses.
