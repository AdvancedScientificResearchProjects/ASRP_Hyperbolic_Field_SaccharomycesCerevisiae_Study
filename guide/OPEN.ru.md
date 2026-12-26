**[English](OPEN.md) | Русский**

[← Исследование влияния гиперболических полей на Saccharomyces cerevisiae](../README.ru.md) · [Указатель страниц](README.ru.md)

<div align="center">

# Открытые вопросы

</div>

Это несоответствия и пробелы, найденные внутри репозитория. <!-- claim:s-saccharomyces-inconsistencies-unfixed -->Ни одно не исправлено: исходные файлы не тронуты<!-- /claim:s-saccharomyces-inconsistencies-unfixed -->, и каждый пункт называет, где он находится.

## Несоответствия внутри репозитория

*№ · Что не сходится · Где · Что это разрешит*

- **1**<br>*Что не сходится:* <!-- claim:s-saccharomyces-prereg-contains-result -->Файл предрегистрации содержит уже полученный результат («found: raises cell count ×1.6–1.8») и впервые закоммичен 2026-06-10, после данных (2026-04-19 — 2026-04-22) и отчёта по плотности;<!-- /claim:s-saccharomyces-prereg-contains-result --> <!-- claim:f-p1-thesis-readme-prereg-primary-outcomes-differ -->README от 2026-04-09 называл первичными исходами ферментацию, файл — счёт клеток, занятость и оценку LLM<!-- /claim:f-p1-thesis-readme-prereg-primary-outcomes-differ --><br>*Где:* `OSF_PREREGISTRATION.md:33`<br>*Что это разрешит:* замороженный апрельский текст страницы OSF
- **2**<br>*Что не сходится:* <!-- claim:s-saccharomyces-reproducible-wording -->README говорит, что эффект «воспроизводим»; отчёт говорит «пока не воспроизводимый эффект»<!-- /claim:s-saccharomyces-reproducible-wording --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:402` против `reports/2026-06-09_density-analysis/report_en.md` (Conclusion)<br>*Что это разрешит:* формулировку нужно решить; отчёт строже
- **3**<br>*Что не сходится:* <!-- claim:f-p1-thesis-readme-stain-strength-inconsistent -->Концентрация красителя записана как «0.1% MB + 0.01% sodium citrate» в таблице метрик и как «0.1 mg/mL in 2% sodium citrate dihydrate» в протоколе<!-- /claim:f-p1-thesis-readme-stain-strength-inconsistent --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:100` против `archive/README_2026-11-19_pre-showcase.md:231` и `reports/experiment_protocol_en.md`<br>*Что это разрешит:* реальный рецепт лаборатории
- **4**<br>*Что не сходится:* В заметке журнала сказано «ускорение 19-й частоты», а <!-- claim:f-p3-design-prereg-channels-are-software-ids -->README утверждает, что номера каналов — идентификаторы ПО управления, а не физические частоты<!-- /claim:f-p3-design-prereg-channels-are-software-ids --><br>*Где:* `data/photos/journal-note.txt:5` против `archive/README_2026-11-19_pre-showcase.md:681`<br>*Что это разрешит:* заявление руководителя по аппаратуре
- **5**<br>*Что не сходится:* <!-- claim:f-p1-thesis-readme-combined-group-no-data -->Комбинированная группа CH17+CH19 есть в README (H9 — H11, таблица дизайна), но не в условиях файла OSF, не в сопоставлении журнала и не в данных; N = 25–50 соответствует пяти группам, в данных четыре<!-- /claim:f-p1-thesis-readme-combined-group-no-data --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:187`<br>*Что это разрешит:* проводилась ли эта группа
- **6**<br>*Что не сходится:* <!-- claim:s-saccharomyces-data-readme-stale -->`data/README.md` говорит о 198 фото и 180 HEIC и что он «NOT attribute photos»<!-- /claim:s-saccharomyces-data-readme-stale -->, что противоречит `data/photos/README.md` (<!--n:images_total-->990<!--/n--> снимков) и сопоставлению журнала<br>*Где:* `data/README.md:44`<br>*Что это разрешит:* обновление хаба данных
- **7**<br>*Что не сходится:* Пилотные слепые прогоны (24 снимка, три «аналитика») предполагают краситель типа метиленового синего; <!-- claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain -->позже исследователь подтвердил отсутствие красителя<!-- /claim:f-p1-thesis-readme-pilot-blind-runs-presumed-stain --><br>*Где:* `results/llm_blind/blind_run_2.json:13`<br>*Что это разрешит:* пометить пилоты как замещённые
- **8**<br>*Что не сходится:* Название регистрации OSF («... Cell Dynamics and Morphology») отличается от подзаголовка README («... Fermentation Dynamics»)<br>*Где:* `OSF_PREREGISTRATION.md` против `archive/README_2026-11-19_pre-showcase.md:1`<br>*Что это разрешит:* какое название зарегистрировано
- **9**<br>*Что не сходится:* README приводит прецедент для CH17 как <!-- claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced -->«найден в исследовании голубых китов»; в репозитории ничто его не обосновывает<!-- /claim:f-p1-thesis-readme-ch17-blue-whale-precedent-unsourced --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:204`<br>*Что это разрешит:* ссылка на источник
- **10**<br>*Что не сходится:* Заявлено «рандомизированное двойное слепое»; <!-- claim:f-p1-thesis-readme-blinding-at-scoring-only -->ослепление применено только при оценке, канал берётся из рукописного журнала, записи о рандомизации нет<!-- /claim:f-p1-thesis-readme-blinding-at-scoring-only --><br>*Где:* `archive/README_2026-11-19_pre-showcase.md:187`, `scripts/llm_analysis/prompts.py`<br>*Что это разрешит:* журнал рандомизации, если он есть

## Что требует доступа вне репозитория

- Сама страница OSF (что именно зарегистрировано 2026-04-04 и DOI регистрации, пока «TBD - pending»).
- Статус казахстанской заявки KZ 2025/1095.1 и её заявители; этот репозиторий называет только номер и «Substantive Exam».
- Рукописный лабораторный журнал (три страницы): <!-- claim:f-p2-density-results-journal-mapping-coverage -->в репозитории перепись с покрытием 99.5%, а не оригиналы<!-- /claim:f-p2-density-results-journal-mapping-coverage -->.
- Сырые оригиналы HEIC: <!-- claim:s-saccharomyces-heic-not-opened -->лежат в `data/photos/original/` и для этой страницы не открывались<!-- /claim:s-saccharomyces-heic-not-opened -->.

## Открытые научные шаги

- **Не менее 5 циклов** при одном протоколе съёмки, чтобы подтвердить или отбросить сигнал плотности; цикл 1 сейчас обращает порядок.
- **Тайм-лапс и поклеточная морфометрия** для проверки гипотезы скорости деления CH19; один снимок её показать не может.
- **Окрашивание и OD600** (жизнеспособность, время удвоения) и зарегистрированные исходы ферментации: пока ничего нет.
- **Масштабная линейка и общий протокол съёмки**, чтобы плотности стали абсолютными, а артефакты съёмки (фокус, разведение, сессия) можно было исключить.
- **Полные скрипты CV-пайплайна** из дорожной карты.

## Заметки к чтению доказательств

- Главные числа пересчитаны из CSV: это проверяет арифметику и сопоставление, но не сами снимки.
- Чтение для CH19 («счёт равен контролю») — *ожидаемый* исход протокола, а не нуль; её проверка — морфология, которая на этом пакете гипотезу не поддерживает.
- Прежний README называет восемь контрибьюторов; двое из них лаборанты и на этих страницах не названы.
