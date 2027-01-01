# The Black Grimoire: Cursebreaker — русификатор

[Скачать ZIP](https://github.com/anfimka/CursebreakerRu/archive/refs/heads/main.zip) · [Версии](https://github.com/anfimka/CursebreakerRu/releases) · [Сообщить об ошибке](https://github.com/anfimka/CursebreakerRu/issues)

Русский перевод игры с уточнёнными описаниями способностей, предметов и черт. Названия характеристик в подсказках согласованы с окном персонажа. В перевод добавлено 95 записей, ещё 1 560 исправлено. Вычитка продолжается.

**Можно играть без модов.** Если вы установите поддерживаемые моды, их подсказки тоже будут на русском.

## Установка на Windows

1. Закройте игру. В библиотеке Steam нажмите правой кнопкой на игру и выберите **Управление → Просмотреть локальные файлы**. В открывшейся папке находится `Cursebreaker.exe`.
2. Если у вас ещё нет BepInEx 5, скачайте [BepInEx для Windows x64](https://github.com/BepInEx/BepInEx/releases/download/v5.4.23.6/BepInEx_win_x64_5.4.23.6.zip). Распакуйте его рядом с `Cursebreaker.exe`, запустите игру один раз и закройте её.
3. Откройте скачанный ZIP русификатора. Внутри папки `CursebreakerRu-main` откройте `dist` и скопируйте оттуда **папку `CursebreakerRu` целиком** в `BepInEx/plugins/`. Если скачали `CursebreakerRu.zip` из раздела Releases, нужная папка лежит прямо в архиве.
4. Запустите игру. Перевод включится автоматически.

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
| [BetterUI](https://github.com/anfimka/CursebreakerMods/blob/main/mods/BetterUI/README.ru.md) | Характеристики, подсказки предметов, способностей и черт, подробности под левым Shift |
| [BuffsReworked](https://github.com/anfimka/CursebreakerMods/blob/main/mods/BuffsReworked/README.ru.md) | Описания усилений, длительность и бонусы за убийства |
| [GatheringSpeed](https://github.com/anfimka/CursebreakerMods/blob/main/mods/GatheringSpeed/README.ru.md) | Описания настроек добычи. Имена параметров остаются английскими |

KeepInventory работает на любом языке и не добавляет надписей. Если игра уже на русском, а подсказки модов остались на английском, убедитесь, что рядом с `ModLocalization.dll` есть папка `Mods` со словарями. Для всех модов достаточно одной копии этой DLL.

## Обновление и удаление

Закройте игру. Для обновления замените папку `BepInEx/plugins/CursebreakerRu` новой версией. Если вы правили перевод вручную, сначала сохраните свою копию вне папки игры.

Для удаления уберите папку `CursebreakerRu` из `plugins`. Остальные моды можно оставить.

## Авторы и благодарности

Спасибо [SamhainGhost](https://boosty.to/samhainghost) за [оригинальный русификатор v1](https://boosty.to/samhainghost/posts/3c6df6bc-2367-44f6-af28-725c780ada32?share=post_link) и разрешение продолжить его поддержку. Команда Black Grimoire Mods дорабатывает перевод игры, развивает ModLocalization и переводит моды.

[Как помочь с переводом](CONTRIBUTING.md) · [Условия распространения](THIRD_PARTY.md)
