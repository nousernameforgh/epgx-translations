# EPGX panel translations

Translations of the user interface of the [EPGX](https://epgx.net) subscription panel ([p.epgx.net](https://p.epgx.net)):
sign-in, registration, "My subscription", statistics, emails.

[Русская версия ниже ↓](#переводы-панели-epgx)

## Files

| File | What it is |
|---|---|
| `en.json` | **Reference** - translate from this one |
| `ru.json` | Russian (maintained together with English) |
| `de.json`, `es.json`, `pt_BR.json` ... | Translations from the community |

Each file is `{"key": "text"}`. The **key** (left) is the same in every language - **never change it**.
Translate only the **text** (right).

## How to translate

1. Copy `en.json` to `XX.json`, where `XX` is the language code: `de`, `es`, `uk`, `pt_BR`, `zh_TW` ...
2. Set `"language.name"` to the name of the language **in that language**: `Deutsch`, `Español`, `Українська`.
   This is what users see in the language switcher.
3. Translate the texts. You do not have to do everything at once - untranslated lines are shown in English.

### Keep as is

- **Placeholders** `:date`, `:count`, `:minutes`, `:email` ... - the panel puts real values there.
  You may move them inside the sentence, but every placeholder from English must stay, and no new ones may appear.
  The check below fails otherwise.
- `**bold**` and line breaks `\n`.
- Brand names: EPGX, epgx.net, iptvx.one, Telegram.

### Plural forms

Texts with `|` have several forms for different numbers. Write the forms **of your language** in its usual order
(English has 2, Russian has 3, Chinese and Japanese - 1):

```
"en": ":count day|:count days"
"ru": ":count день|:count дня|:count дней"
"de": ":count Tag|:count Tage"
"ja": ":count日"
```

Forms like `{1} :count day|[2,*] :count days` mean "exactly 1" and "2 and more" - you may use them too.

## How to send

- **Pull request** with your `XX.json` - the best way. A check runs automatically and shows errors and how much is translated.
- No GitHub experience? Open an [issue](../../issues/new) and attach the file.

Check locally: `python3 scripts/check.py`

After review the translation is added to the panel and appears in the language switcher.
When new texts appear in the panel, `en.json` is updated - the check shows what is missing in each language.

## License

[MIT](LICENSE). By sending a translation you agree that it is published under this license.

---

# Переводы панели EPGX

Переводы интерфейса панели подписки [EPGX](https://epgx.net) ([p.epgx.net](https://p.epgx.net)):
вход, регистрация, «Моя подписка», статистика, письма.

## Файлы

| Файл | Что это |
|---|---|
| `en.json` | **Образец** - переводить с него |
| `ru.json` | Русский (ведётся вместе с английским) |
| `de.json`, `es.json`, `pt_BR.json` … | Переводы от сообщества |

Каждый файл - `{"ключ": "текст"}`. **Ключ** (слева) одинаковый во всех языках - **не меняйте его**.
Переводится только **текст** (справа).

## Как перевести

1. Скопируйте `en.json` в `XX.json`, где `XX` - код языка: `de`, `es`, `uk`, `pt_BR`, `zh_TW` …
2. В `"language.name"` напишите название языка **на нём самом**: `Deutsch`, `Español`, `Українська`.
   Его юзеры видят в переключателе языков.
3. Переведите тексты. Не обязательно всё сразу - непереведённое показывается по-английски.

### Не трогать

- **Подстановки** `:date`, `:count`, `:minutes`, `:email` … - панель вставляет туда настоящие значения.
  Переставлять внутри фразы можно, но все подстановки из английского должны остаться, новых быть не должно.
  Иначе проверка не пропустит.
- `**жирный**` и переносы строк `\n`.
- Названия: EPGX, epgx.net, iptvx.one, Telegram.

### Формы числа

Тексты с `|` - несколько форм для разных чисел. Пишите формы **своего языка** в обычном порядке
(в английском 2, в русском 3: 1 / 2-4 / 5 и больше, в китайском и японском - 1). Примеры - выше.

## Как прислать

- **Pull request** с вашим `XX.json` - лучший способ. Проверка запустится сама и покажет ошибки и процент перевода.
- Не работаете с GitHub? Откройте [issue](../../issues/new) и приложите файл.

Проверить у себя: `python3 scripts/check.py`

После проверки перевод добавляется в панель и появляется в переключателе языков.
Когда в панели появляются новые тексты, обновляется `en.json` - проверка покажет, чего не хватает в каждом языке.

## Лицензия

[MIT](LICENSE). Присылая перевод, вы соглашаетесь опубликовать его на этих условиях.
