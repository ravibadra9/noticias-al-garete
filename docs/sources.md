# News sources

Tested 16 Dec 2026 with `news-collector/collect.py`: 523 articles, 398 story clusters, ~15 seconds.

| Source | Articles / 24h | Method |
|---|---|---|
| El Nuevo Día | 103 | news sitemap |
| Radar Boricua | 96 | news sitemap |
| Primera Hora | 68 | news sitemap |
| El Vocero | 51 | Google News `site:` feed (own feed returns 429) |
| TeleOnce | 48 | Google News `site:` feed |
| WAPA | 47 | Google News `site:` feed (site has a bot check; headlines and links only) |
| Metro PR | 41 | RSS |
| Periódico La Perla | 25 | Google News `site:` feed |
| Telemundo PR | 11 | RSS |
| NotiCel | 10 | RSS |
| La Voz Digital | 10 | RSS |
| Foro Noticioso | 10 | RSS |
| Victoria 840 | 3 | WordPress REST API |
| NWS San Juan | alerts | api.weather.gov |

For verification: Policía de Puerto Rico https://x.com/PRPDNoticias, https://policia.pr.gov

Not covered by the collector (candidates for Muse): Facebook posts of the Police and municipalities, viral TikTok/Facebook/Instagram video, CCTV and phone clips. Every item needs link, town, date and who posted it.

Many feeds return only the latest 10-50 items, so run the collector every few hours on a full news day. Each run overwrites that day's output.
