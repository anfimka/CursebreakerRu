# The Black Grimoire: Cursebreaker — русификатор

[Скачать CursebreakerRu.zip](https://github.com/anfimka/CursebreakerRu/releases/latest/download/CursebreakerRu.zip) · [Скачать BepInEx 5 для Windows x64](https://github.com/BepInEx/BepInEx/releases/download/v5.4.23.6/BepInEx_win_x64_5.4.23.6.zip) · [Сообщить об ошибке](https://github.com/anfimka/CursebreakerRu/issues)

Русский перевод игры с уточнёнными описаниями способностей, предметов и черт. Названия характеристик в подсказках согласованы с окном персонажа. Вычитка продолжается.

**Можно играть без модов.** Если вы установите поддерживаемые моды, их подсказки тоже будут на русском.

> **Настоятельно рекомендую установить [WiderTooltips](https://github.com/anfimka/CursebreakerMods/blob/main/mods/BetterUI/README.ru.md).** Русский текст может не помещаться в стандартные подсказки. Этот модуль BetterUI по умолчанию увеличивает ширину подсказок предметов, способностей и черт на 20%.
>
> Модуль можно установить отдельно. При закрытой игре скачайте [WiderTooltips.dll](https://github.com/anfimka/CursebreakerMods/raw/refs/heads/main/mods/BetterUI/dist/BetterUI/WiderTooltips.dll) и положите файл в папку `BepInEx/plugins/BetterUI/`. Если папки нет, создайте её.

## Установка на Windows

1. Закройте игру. В библиотеке Steam нажмите правой кнопкой на игру и выберите **Управление → Просмотреть локальные файлы**. В открывшейся папке находится `Cursebreaker.exe`.
2. Если у вас ещё нет BepInEx 5, скачайте [BepInEx для Windows x64](https://github.com/BepInEx/BepInEx/releases/download/v5.4.23.6/BepInEx_win_x64_5.4.23.6.zip). Распакуйте содержимое архива в папку игры. Файл `winhttp.dll` должен лежать рядом с `Cursebreaker.exe`. Запустите игру один раз и закройте её.
3. Скачайте [CursebreakerRu.zip](https://github.com/anfimka/CursebreakerRu/releases/latest/download/CursebreakerRu.zip) из [Releases](https://github.com/anfimka/CursebreakerRu/releases).
4. Перетащите папку `CursebreakerRu` из архива в `BepInEx/plugins/`.
5. Запустите игру. Перевод включится автоматически.

Если меню осталось на английском, проверьте расположение файлов. Между `plugins` и `CursebreakerRu` не должно быть дополнительной папки.

```text
BepInEx/plugins/CursebreakerRu/
├── CursebreakerRu.dll
├── ru_localization.json
├── ModLocalization.dll
└── Mods/
```

## Поддерживаемые моды

[Моды устанавливаются отдельно](https://github.com/anfimka/CursebreakerMods/blob/main/README.ru.md). Перевод для них уже входит в русификатор.

| Мод | Что переведено |
| --- | --- |
| [BetterUI](https://github.com/anfimka/CursebreakerMods/blob/main/mods/BetterUI/README.ru.md) | Характеристики, сравнение экипировки, подсказки способностей и черт, подробности под левым Shift и описания настроек интерфейса |
| [BuffsReworked](https://github.com/anfimka/CursebreakerMods/blob/main/mods/BuffsReworked/README.ru.md) | Длительность усилений, условия получения бонусов за убийства и правила обновления таймеров |
| [GatheringSpeed](https://github.com/anfimka/CursebreakerMods/blob/main/mods/GatheringSpeed/README.ru.md) | Описания настроек добычи. Имена параметров остаются английскими |
| [KeepInventory](https://github.com/anfimka/CursebreakerMods/blob/main/mods/KeepInventory/README.ru.md) | Окно смерти и обучающая подсказка о сохранении вещей и экипировки |

Если игра уже на русском, а подсказки модов остались на английском, убедитесь, что рядом с `ModLocalization.dll` есть папка `Mods` со словарями. Для всех модов достаточно одной копии этой DLL.

## Обновление и удаление

Закройте игру. Если вы правили перевод вручную, сохраните свою копию вне папки игры. Скачайте новый **CursebreakerRu.zip** из [Releases](https://github.com/anfimka/CursebreakerRu/releases) и замените папку `CursebreakerRu` в `BepInEx/plugins/`.

Для удаления уберите папку `CursebreakerRu` из `plugins`. Остальные моды можно оставить.

## Что изменилось по сравнению с оригиналом

<!-- translation-stats -->
По сравнению с версией SamhainGhost v1 изменено **6,36%** записей (1 560 из 24 532). Добавлено новых записей — **95**.

В текущем словаре доля изменённых и новых записей составляет **6,72%** (1 655 из 24 627).
<!-- /translation-stats -->

Сравнение учитывает записи словаря игры. Исправленная опечатка и полностью переписанная реплика считаются по одной записи. Переводы модов в расчёт не входят.

## Авторы и благодарности

Спасибо [SamhainGhost](https://boosty.to/samhainghost) за [оригинальный русификатор v1](https://boosty.to/samhainghost/posts/3c6df6bc-2367-44f6-af28-725c780ada32?share=post_link) и разрешение продолжить его поддержку.

**anfimka** дорабатывает перевод игры и добавляет поддержку модов с помощью ChatGPT **Astra 6.3**.

[Как помочь с переводом](CONTRIBUTING.md) · [Условия распространения](THIRD_PARTY.md)
