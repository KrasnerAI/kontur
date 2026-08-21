---
created: 2026-08-21
updated: 2026-08-21
tags: [project, technoprom, qr, trustpack, github-pages]
status: active
---

# kontur — QR-карточка контур-теста для Технопром-2026

Мини-сайт + печатная карточка по форме бэджа. QR ведёт на страницу-тест «Сверь свой контур за 30 секунд» (3 вопроса из доклада → вердикт → запись на разбор в Telegram + сохранить контакт vCard).

Связано с проектом [[../TECHNOPROM/README|ТЕХНОПРОМ]].

## Что где

- [docs/index.html](docs/index.html) — страница контур-теста (источник GitHub Pages)
- [docs/krasner.vcf](docs/krasner.vcf) — vCard для «Сохранить контакт»
- [print/generate_card.py](print/generate_card.py) — генератор QR + печатной карточки
- [print/kontur-badge_90x120_v01.png](print/kontur-badge_90x120_v01.png) — макет 90×120 мм (+3 мм bleed, 300 dpi)
- [print/kontur-badge_90x120_v01.pdf](print/kontur-badge_90x120_v01.pdf) — то же в PDF под типографию

## Публикация

- Хостинг: **GitHub Pages**, источник — ветка `main`, папка `/docs` — **опубликовано, живо**
- URL: **https://krasnerai.github.io/kontur/**
- QR на карточке ведёт на этот URL. При смене URL — перегенерировать карточку.
- vCard отдаётся с MIME `text/x-vcard`, кнопка «Сохранить контакт» — без атрибута `download`, чтобы iOS открывал карточку контакта, а не файл (проверено на iPhone 2026-08-21).

## Печать

- Размер после реза: 90×120 мм. В макете заложен вылет 3 мм (полный размер 96×126).
- Материал: карточка на шнурок / стикер на бэдж. Ламинация — по желанию (на скан QR не влияет).
- QR ~36 мм — сканируется с 30–40 см. Не масштабировать меньше 25 мм.

## Перегенерация карточки

```powershell
cd print
python generate_card.py
```
