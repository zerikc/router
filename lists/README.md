# Отдельные сервисы

Исходные файлы для импорта в Keenetic. Один домен на строку; поддомены включаются автоматически.

Изменяйте эти файлы, затем выполните `python3 scripts/build_lists.py` из корня проекта.

Источники подтверждают использование доменов, но не обязательность VPN для каждого адреса.
Старые записи с источником `legacy` сохраняются для совместимости; их принадлежность заново не удостоверялась.

| Сервис | Файл | Доменов | Источники |
|---|---|---:|---|
| Контент и иллюстрации 18+ | [adult/illustrations.txt](adult/illustrations.txt) | 5 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Pornhub — 18+ | [adult/pornhub.txt](adult/pornhub.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| AI-конструкторы | [ai/builders.txt](ai/builders.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| ChatGPT / OpenAI / Sora | [ai/chatgpt.txt](ai/chatgpt.txt) | 14 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [openai](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps) |
| Claude / Anthropic | [ai/claude.txt](ai/claude.txt) | 5 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [claude-network](https://code.claude.com/docs/en/network-config) |
| Microsoft Copilot | [ai/copilot.txt](ai/copilot.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Генерация изображений, видео и звука | [ai/creative.txt](ai/creative.txt) | 8 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Cursor | [ai/cursor.txt](ai/cursor.txt) | 6 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [cursor](https://cursor.com/docs/enterprise/network-configuration) |
| GitHub Copilot | [ai/github-copilot.txt](ai/github-copilot.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [github-copilot-network](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference) |
| Gemini, NotebookLM и Google AI | [ai/google.txt](ai/google.txt) | 27 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [google_ai](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Services/google_ai.lst) |
| Grok | [ai/grok.txt](ai/grok.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| JetBrains AI / Junie | [ai/jetbrains.txt](ai/jetbrains.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [jetbrains](https://youtrack.jetbrains.com/articles/SUPPORT-A-297/How-to-allow-access-to-JetBrains-AI-Assistant-Junie-in-the-company-network-firewall-proxy) |
| Модели и API: Hugging Face, Mistral, OpenRouter | [ai/models.txt](ai/models.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Poe и Character.AI | [ai/other-chat.txt](ai/other-chat.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Perplexity | [ai/perplexity.txt](ai/perplexity.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Windsurf / Codeium | [ai/windsurf.txt](ai/windsurf.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Флибуста | [books/flibusta.txt](books/flibusta.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| LibriVox: аудиокниги | [books/librivox.txt](books/librivox.txt) | 1 | [router-observed](../review/address-refresh-2026-12-30.json), [librivox](https://librivox.org/pages/about-librivox/) |
| Notepad++ | [dev-tools/notepad-plus-plus.txt](dev-tools/notepad-plus-plus.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| HashiCorp, Terraform, Grafana — по необходимости | [dev-tools/tools.txt](dev-tools/tools.txt) | 3 | [geoblock](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Categories/geoblock.lst) |
| Аниме: существующие сайты и CDN | [entertainment/anime.txt](entertainment/anime.txt) | 18 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Каталоги аниме и визуальных новелл | [entertainment/catalogs.txt](entertainment/catalogs.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Дорамы | [entertainment/dorama.txt](entertainment/dorama.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Манга и тексты | [entertainment/manga.txt](entertainment/manga.txt) | 8 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Roblox | [games/roblox.txt](games/roblox.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| TMDB: метаданные медиаклиентов | [media/catalogs.txt](media/catalogs.txt) | 2 | [geoblock](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Categories/geoblock.lst) |
| Disney+ | [media/disney.txt](media/disney.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Fanart.TV: медиакаталог и API | [media/fanart.txt](media/fanart.txt) | 1 | [fanart](https://api.fanart.tv/) |
| HDRezka: существующие зеркала и CDN | [media/hdrezka.txt](media/hdrezka.txt) | 15 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| KinoPub: существующие зеркала и CDN | [media/kinopub.txt](media/kinopub.txt) | 24 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [router-observed](../review/address-refresh-2026-12-30.json), [kinopub-assets](https://kino.watch/user/login) |
| MDBList: списки и метаданные фильмов | [media/mdblist.txt](media/mdblist.txt) | 1 | [router-observed](../review/address-refresh-2026-12-30.json), [mdblist](https://docs.mdblist.com/docs/api) |
| SoundCloud, Deezer, Tidal | [media/music.txt](media/music.txt) | 5 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Netflix | [media/netflix.txt](media/netflix.txt) | 8 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| OMDb: медиакаталог и API | [media/omdb.txt](media/omdb.txt) | 1 | [omdb](https://www.omdbapi.com/) |
| Spotify | [media/spotify.txt](media/spotify.txt) | 11 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Trakt: медиакаталог и API | [media/trakt.txt](media/trakt.txt) | 1 | [trakt](https://developer.trakt.tv/docs/api-url) |
| Twitch | [media/twitch.txt](media/twitch.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Vimeo | [media/vimeo.txt](media/vimeo.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| YouTube | [media/youtube.txt](media/youtube.txt) | 18 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Discord | [messengers/discord.txt](messengers/discord.txt) | 21 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [discord](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Services/discord.lst) |
| LINE | [messengers/line.txt](messengers/line.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Element / Matrix | [messengers/matrix.txt](messengers/matrix.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Signal | [messengers/signal.txt](messengers/signal.txt) | 7 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [signal](https://support.signal.org/hc/en-us/articles/360007320291-Firewall-and-Internet-settings) |
| Slack | [messengers/slack.txt](messengers/slack.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [slack-files](https://docs.slack.dev/reference/methods/files.sharedPublicURL/), [slack-images](https://slack.engineering/traffic-101-packets-mostly-flow/) |
| Telegram: сайты и веб-версия | [messengers/telegram.txt](messengers/telegram.txt) | 17 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Threema | [messengers/threema.txt](messengers/threema.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Viber: доменный список | [messengers/viber.txt](messengers/viber.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Wire | [messengers/wire.txt](messengers/wire.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| NNM-Club | [misc/nnmclub.txt](misc/nnmclub.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| RuTracker | [misc/rutracker.txt](misc/rutracker.txt) | 1 | [router-observed](../review/address-refresh-2026-12-30.json), [block](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Categories/block.lst) |
| Speedtest: сайт | [misc/speedtest.txt](misc/speedtest.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Новости и СМИ | [news/media.txt](news/media.txt) | 176 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Proton | [privacy/proton.txt](privacy/proton.txt) | 5 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Загрузка VPN-инструментов и документация | [privacy/vpn-tools.txt](privacy/vpn-tools.txt) | 4 | [block](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Categories/block.lst) |
| Bluesky | [social/bluesky.txt](social/bluesky.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Pixiv, Imgur, Tumblr, Pinterest | [social/images.txt](social/images.txt) | 6 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| LinkedIn | [social/linkedin.txt](social/linkedin.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Medium | [social/medium.txt](social/medium.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Instagram, Facebook, WhatsApp, Threads | [social/meta.txt](social/meta.txt) | 23 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Patreon | [social/patreon.txt](social/patreon.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Reddit | [social/reddit.txt](social/reddit.txt) | 4 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Snapchat | [social/snapchat.txt](social/snapchat.txt) | 6 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| TikTok | [social/tiktok.txt](social/tiktok.txt) | 16 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [tiktok](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Services/tiktok.lst) |
| X / Twitter | [social/x.txt](social/x.txt) | 20 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Adobe | [software/adobe.txt](software/adobe.txt) | 6 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Canva, Miro, Sketch, Figma | [software/design.txt](software/design.txt) | 12 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [miro-network](https://help.miro.com/hc/en-us/articles/20857452690706-Miro-domains-reference), [canva-network](https://www.canva.com/help/allow-canva-through-firewall/), [figma-network](https://help.figma.com/hc/en-us/articles/19424714305943-Adjust-your-network-settings) |
| JetBrains: IDE и загрузки | [software/jetbrains.txt](software/jetbrains.txt) | 1 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Notion | [software/notion.txt](software/notion.txt) | 7 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da), [notion](https://www.notion.com/help/allowlist-ip) |
| NVIDIA | [software/nvidia.txt](software/nvidia.txt) | 1 | [router-observed](../review/address-refresh-2026-12-30.json), [nvidia](https://www.nvidia.com/en-us/about-nvidia/) |
| iMazing, Aqara, Termius | [software/utilities.txt](software/utilities.txt) | 3 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
| Google Meet | [video-calls/google-meet.txt](video-calls/google-meet.txt) | 4 | [google_meet](https://github.com/itdoginfo/allow-domains/blob/e89e5a8957989faefadd37df303f44b669716d52/Services/google_meet.lst) |
| Zoom: домены | [video-calls/zoom.txt](video-calls/zoom.txt) | 2 | [legacy](https://github.com/zerikc/router/tree/4ca29f6d095a2a2e206dce6a60c5bc94a0ddc6da) |
