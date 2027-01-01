# Русификатор Cursebreaker

[Все моды](https://github.com/anfimka/CursebreakerMods/blob/main/README.ru.md) · [Скачать файлы](dist/CursebreakerRu/) · [Перевести моды на другой язык](https://github.com/anfimka/CursebreakerMods/blob/main/localization/TRANSLATING.ru.md)

Русский перевод The Black Grimoire: Cursebreaker с исправлениями терминологии, подсказок и описаний механик. Моды устанавливаются по желанию.

**Оригинальный плагин и основа перевода** — [SamhainGhost](https://boosty.to/samhainghost), [версия 1 от 25.10.2026](https://boosty.to/samhainghost/posts/3c6df6bc-2367-44f6-af28-725c780ada32?share=post_link).

С разрешения SamhainGhost мы продолжаем работу над переводом и выпускаем обновления с оригинальным плагином и доработанным словарём игры.

**Вычитка, дополнения, перевод модов и разработка ModLocalization** — Black Grimoire Mods contributors.

В текущем словаре 24 627 записей. По сравнению с исходной версией добавлено 95 и изменено 1 560 записей. Вычитка продолжается.

## Требования

Для установки нужен BepInEx. В проекте проверена версия 5.4.23.6.

## Установка

Закройте игру. Скачайте **CursebreakerRu.zip** в разделе [Releases](https://github.com/anfimka/CursebreakerRu/releases) и распакуйте в `BepInEx/plugins/`. При установке из исходников скопируйте папку [CursebreakerRu](dist/CursebreakerRu/) из `dist/` в `BepInEx/plugins/`. Внутри должны находиться две DLL, файл ru_localization.json и папка Mods. Плагин `CursebreakerRu.dll` читает перевод из соседнего `ru_localization.json`.

## Поддержка модов

Вместе с переводом игры устанавливаются `ModLocalization.dll` и папка `Mods/`. Их можно использовать самостоятельно для перевода модов. В таком случае текст основной игры останется английским. Перезапустите игру после изменения словарей.

| Словарь | Назначение |
|---|---|
| Common.json | Общие характеристики, единицы измерения и время |
| BetterUI.json | Подсказки, подробности под Shift, крафт и описания настроек |
| BuffsReworked.json | Описания усилений, таймеров и бонусов |
| GatheringSpeed.json | Описания настроек добычи |

Моды устанавливаются по желанию. KeepInventory не добавляет собственных надписей. Секции, имена параметров и журнал BepInEx остаются на английском. Модули обращаются за переводом при первом использовании, поэтому словари отсутствующих модов не читаются. При отсутствии ключа выводится английская строка. Значения из словаря игры могут дополнительно обрабатываться исходным плагином.

## Проверка и выпуск

Выполните из корня проекта в Python 3.10 или новее.

    python -X utf8 tools/verify.py
    python tools/release.py

Первая команда проверяет исходную DLL, словарь игры, ключи и подстановки перевода модов. Вторая сверяет состав папки установки. Игра и исходники модов не требуются. Файл tools/keys.json описывает ожидаемые ключи и разметку текущей версии модов.

Для выпуска запустите Prepare draft release в GitHub Actions с новым тегом. Проверьте собранный черновик перед публикацией. Для локальной упаковки в новую папку используйте команду python tools/release.py --output release.

## Обновление и исходники

Перед обновлением закройте игру и сохраните собственные правки вне plugins. Замените папку CursebreakerRu новой версией. Для удаления уберите эту папку при закрытой игре.

[Исходники ModLocalization](https://github.com/anfimka/CursebreakerMods/tree/main/localization/modules/ModLocalization) и [словари модов](dist/CursebreakerRu/Mods/) доступны по [MIT](LICENSE-ModLocalization.txt). Оригинальная DLL и [доработанный словарь игры](dist/CursebreakerRu/ru_localization.json) имеют [отдельные условия распространения](THIRD_PARTY.md). Исходников оригинальной DLL в проекте нет.
