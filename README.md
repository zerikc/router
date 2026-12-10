# Обход блокировок на Keenetic по доменам

Списки доменов для выборочной маршрутизации через VPN на роутере Keenetic.
Подключайте только нужные сервисы: присутствие сайта в списке не означает,
что он обязательно недоступен напрямую у вашего провайдера.

## Как выбрать список

- **Отдельный сервис:** выберите файл из [каталога сервисов](lists/README.md).
- **Раздел:** используйте файл из `categories/`, например
  [мессенджеры](categories/messengers.txt), [музыка](categories/music.txt) или
  [AI-инструменты разработки](categories/ai-development.txt).
- **Прежние файлы `01`–`14`:** ссылки и состав сервисов сохранены. Это сборные
  списки из тех же исходников, с дополнениями и без доменов карантина.
  Например, `09-blocked-other.txt` по-прежнему включает Signal, Proton и Roblox,
  а `13-anime.txt` — также мангу, дорамы и контент 18+. Новые разделы позволяют
  выбирать их отдельно.

В каждом импортируемом `.txt` один домен на строку, без комментариев и `*`.
Поддомены включаются автоматически: `claude.ai` покрывает `api.claude.ai`.
Файлы сервисов, разделов и старые сборные списки пересекаются; выбирайте один
удобный способ подключения. Не направляйте один сервис через разные VPN
одновременно без проверки правил маршрутизации.

Списки в GitHub не обновляют уже вставленные в роутер записи автоматически.
При обновлении замените содержимое соответствующего списка на роутере,
чтобы удалить также записи, перенесённые в карантин.

## Сборные списки

Таблица обновляется командой `python3 scripts/build_lists.py`.

<!-- BEGIN GENERATED LISTS -->

| Файл | Сервисы | Доменов |
|---|---|---:|
| [01-ai.txt](01-ai.txt) | AI-сервисы и инструменты разработки | 73 |
| [02-youtube.txt](02-youtube.txt) | YouTube | 18 |
| [03-instagram-facebook-whatsapp.txt](03-instagram-facebook-whatsapp.txt) | Instagram, Facebook, WhatsApp, Threads | 23 |
| [04-telegram.txt](04-telegram.txt) | Telegram: сайты и веб-версия | 17 |
| [05-twitter.txt](05-twitter.txt) | X / Twitter | 20 |
| [06-discord.txt](06-discord.txt) | Discord: домены | 21 |
| [07-kinopub.txt](07-kinopub.txt) | KinoPub: зеркала и CDN | 24 |
| [08-media.txt](08-media.txt) | Видео, музыка и социальные сервисы | 63 |
| [09-blocked-other.txt](09-blocked-other.txt) | Signal, Viber, Proton, Roblox и другие сервисы | 34 |
| [10-software.txt](10-software.txt) | Программы и дизайн | 21 |
| [11-messengers.txt](11-messengers.txt) | Slack, Zoom, LINE, Matrix, Threema, Wire | 10 |
| [12-hdrezka.txt](12-hdrezka.txt) | HDRezka: зеркала и CDN | 15 |
| [13-anime.txt](13-anime.txt) | Аниме, манга, дорамы и контент 18+ | 38 |
| [14-news.txt](14-news.txt) | Новости и СМИ | 176 |
| [categories/ai-chat.txt](categories/ai-chat.txt) | AI-чаты и модели | 51 |
| [categories/ai-development.txt](categories/ai-development.txt) | AI-инструменты разработки | 14 |
| [categories/ai-creative.txt](categories/ai-creative.txt) | Генерация изображений, видео и звука | 8 |
| [categories/video.txt](categories/video.txt) | Видео и трансляции | 35 |
| [categories/music.txt](categories/music.txt) | Музыка | 16 |
| [categories/social.txt](categories/social.txt) | Социальные сервисы | 83 |
| [categories/messengers.txt](categories/messengers.txt) | Мессенджеры | 54 |
| [categories/video-calls.txt](categories/video-calls.txt) | Видеосвязь: домены | 6 |
| [categories/privacy.txt](categories/privacy.txt) | Почта и приватность: Proton | 5 |
| [categories/vpn-tools.txt](categories/vpn-tools.txt) | VPN-инструменты: загрузки и документация | 4 |
| [categories/games.txt](categories/games.txt) | Игры: Roblox | 4 |
| [categories/dev-tools.txt](categories/dev-tools.txt) | Инструменты разработки | 5 |
| [categories/software.txt](categories/software.txt) | Программы и дизайн | 21 |
| [categories/media-catalogs.txt](categories/media-catalogs.txt) | Метаданные медиаклиентов | 2 |
| [categories/anime.txt](categories/anime.txt) | Аниме | 18 |
| [categories/manga.txt](categories/manga.txt) | Манга и тексты | 8 |
| [categories/dorama.txt](categories/dorama.txt) | Дорамы | 3 |
| [categories/anime-catalogs.txt](categories/anime-catalogs.txt) | Каталоги аниме | 4 |
| [categories/adult.txt](categories/adult.txt) | Контент 18+ | 7 |
| [categories/news.txt](categories/news.txt) | Новости и СМИ | 176 |
| [categories/books.txt](categories/books.txt) | Книги | 1 |
| [categories/other.txt](categories/other.txt) | Прочие сервисы | 3 |

<!-- END GENERATED LISTS -->

IP-маршруты импортируются отдельно:

| Файл | Назначение | Подсетей IPv4 |
|---|---|---:|
| [telegram-ip.bat](telegram-ip.bat) | Telegram: подключения по IP | 9 |
| [meta-ip.bat](meta-ip.bat) | Диапазоны Meta для Instagram, Facebook, WhatsApp | 34 |

## Установка

Для встроенной вкладки **«Маршруты DNS» нужна KeeneticOS 5.0 или новее**.
См. [документацию Keenetic](https://support.keenetic.com/hero/kn-1011/en/51150-dns-based-routes.html).
Возможность обновления зависит от модели роутера.

1. Сохраните резервную копию конфигурации. Удаляйте только прежние маршруты обхода,
   которые заменяете новыми. Сохраните нужные маршруты локальных сетей и других VPN,
   а также IP-маршруты Telegram и Meta, если продолжаете ими пользоваться.
2. Откройте «Маршрутизация» → «Маршруты DNS». Создайте список доменных имён,
   вставьте содержимое выбранного `.txt` и сохраните. Затем создайте правило
   маршрутизации для этого списка и укажите ваше VPN-подключение.
3. Для приложения Telegram дополнительно импортируйте `telegram-ip.bat`:
   «Маршрутизация» → «Загрузить из файла», интерфейс — ваш VPN.
   При необходимости направлять диапазоны Meta через VPN импортируйте `meta-ip.bat`.
   Эти файлы предназначены для импорта в Keenetic, а не для запуска на компьютере.
4. Переподключите устройства к Wi-Fi или очистите DNS-кэш
   (`ipconfig /flushdns` в Windows) и перезапустите приложения.

## DNS и IPv6

Маршруты DNS зависят от запросов, проходящих через DNS-прокси роутера.
При проблемах отключите собственный DoH в браузере, «Частный DNS» на Android
и «Частный узел iCloud» на устройствах Apple, чтобы запросы шли через Keenetic.
На роутере можно использовать DoT или DoH к выбранному DNS-серверу вместо DNS
провайдера; например, Cloudflare DoT: `1.1.1.1`, имя `cloudflare-dns.com`.

IP-файлы этого проекта покрывают только **IPv4**. Если VPN не маршрутизирует IPv6,
отключите IPv6 у подключения провайдера, чтобы IPv6-трафик не обходил VPN.
При использовании IPv6 через VPN настройте соответствующие маршруты отдельно.
В [официальном списке Telegram](https://core.telegram.org/resources/cidr.txt)
есть также IPv6-подсети.

## Ограничения и звонки

- DNS-маршруты строятся по IP-адресам из DNS-ответов. Общие адреса CDN могут
  использоваться несколькими сайтами, поэтому обещать строгое разделение всего
  трафика по сервисам нельзя.
- **Discord, Signal, Viber, Telegram, WhatsApp, Instagram и Zoom:** доменный список
  не гарантирует работу всех звонков. Нужна поддержка требуемых UDP-соединений
  в VPN; прямые соединения между участниками могут обходить серверные диапазоны.
  Проверяйте сообщения, файлы, голос и видео отдельно.
- **ChatGPT Voice:** при проблемах с голосом используйте актуальные диапазоны
  из [официального JSON](https://openai.com/chatgpt-voice.json). Они меняются;
  требования UDP/3478 и TCP/443 описаны в
  [справке OpenAI](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps).
- **Zoom:** IP-диапазоны и порты для конференций опубликованы в
  [сетевых требованиях Zoom](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0060548).
  Доменные списки Zoom/Meet в проекте не заменяют проверку медиасоединений.
- **Medium и Notion:** пользовательские сайты на собственных доменах могут
  требовать отдельных правил.
- **Speedtest:** сервер измерения выбирается отдельно; список сайта не гарантирует
  измерение именно скорости VPN.
- **FaceTime и iCloud:** маршрут `17.0.0.0/8` затронет весь этот диапазон Apple,
  включая другие сервисы. Не используйте его как универсальное исправление звонков.

## Результаты проверки 8 декабря 2026 года

Проверены 557 исходных доменов: 476 имели A/AAAA, 61 возвращал NODATA,
16 — NXDOMAIN, 4 — SERVFAIL. Проблемные 20 записей вынесены в
[карантин](quarantine/README.md), с исходными файлами и результатами DNS-проверок.
NODATA у корневого домена не означает неисправность поддоменов и само по себе
не является основанием для удаления.

IPv4-маршруты Telegram совпали с официальным списком. 34 диапазона Meta совпали
с объединёнными IPv4-анонсами AS32934 за 24 ноября — 8 декабря 2026 года
по [RIPEstat](https://stat.ripe.net/data/announced-prefixes/data.json?resource=AS32934).
IP-файлы оставлены без изменений. Это проверка адресных списков, а не гарантия
всех направлений звонков или доступности через конкретный VPN.

У дополнений есть ссылки на источники в [каталоге сервисов](lists/README.md)
и `catalog.json`. Подтверждённое использование адреса сервисом не означает,
что его обязательно нужно направлять через VPN. Общественные списки —
вспомогательный источник, а не гарантия полноты или принадлежности домена.
Неподтверждённые перенаправления, широкие общие зависимости и вопросы TLS
зафиксированы в [очереди проверки](review/pending.json).

## Обновление списков

Нужен Python 3.9 или новее; внешние пакеты не требуются.

1. Измените файл сервиса в `lists/`. Для нового файла добавьте название,
   источник и нужные сборные списки в `catalog.json`.
2. Выполните сборку и проверки из корня проекта:

   ```sh
   python3 scripts/build_lists.py
   python3 scripts/build_lists.py --check
   python3 -m unittest discover -s tests -v
   ```

Не редактируйте сборные `.txt` в корне и `categories/` вручную: сборка заменит их.
Она также обновляет таблицу выше и каталог сервисов. Проверки работают без сети:
синтаксис доменов, повторы, маски подсетей, исключение карантина, актуальность
сборных файлов и сохранение прежнего покрытия. Они не заменяют DNS-проверку
и испытание сервисов на роутере.

Для поиска недостающих адресов используйте документацию сервиса, вкладку
**Network** в инструментах разработчика браузера и журнал DNS/соединений роутера.
Добавляйте точные имена общих облачных хостов; правила на весь `googleapis.com`,
`amazonaws.com`, `cloudfront.net` или `clients6.google.com` могут направить
через VPN много постороннего трафика.
