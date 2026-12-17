# ytptube for TOS 7 (TerraMaster App Center package)

A TOS 7 Docker application package for ytptube 2.8.5,
packaged unmodified from the official upstream Docker image.
Official site: https://github.com/arabcoders/ytptube
Help / documentation: https://github.com/arabcoders/ytptube/blob/v2.8.5/FAQ.md
Source repository: https://github.com/fe2131-art/tos-ytptube
Publisher: fe2131-art

## Package contents

The submitted package (`ytptube-fe2131art.tar.gz`, attached to this
repository's Releases) contains exactly four files at the root:
`config.ini`, `ytptube-fe2131art.lang`, `ytptube-fe2131art.svg` and
`docker-compose.yml`, per Chapter 9 of the TOS 7 Application
Development Guide. This repository holds the package sources
(`src/`), the build script (`build_packages.py`) and the upstream
licence text (`upstream-LICENSE.txt`).

## Privacy policy

Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-ytptube#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the MIT licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-ytptube (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: YTPTube is a yt-dlp front end, so downloading sends requests to the video sites you ask it to fetch from (YouTube and any other site yt-dlp supports); only the URLs, cookies and options you enter are sent, and only to those sites. At every container start the app would normally download the newest yt-dlp from PyPI (https://pypi.org) and check GitHub for a newer app and yt-dlp version (https://api.github.com/repos/arabcoders/ytptube/releases/latest and https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest), but this package turns both off (YTP_YTDLP_AUTO_UPDATE=false, YTP_CHECK_FOR_UPDATES=false), so the yt-dlp and app versions stay as shipped in the pinned image; turn them back on only if you want the app to self-update. The bundled PO-token provider (bgutil-ytdlp-pot-provider) runs inside the container on localhost port 4416 only and is not published; it contacts YouTube's servers to obtain a proof-of-origin token when a download needs one. By default the UI may fetch a random background picture from https://unsplash.it, https://picsum.photos or https://www.bing.com (Bing daily image) when it loads; set YTP_PICTURES_BACKENDS to change the list. Notifications go out only if you configure them (Apprise or a direct HTTP webhook, both off by default) and then only to the service you configured. No analytics or telemetry are sent by the app itself. Your account, presets, tasks, history and downloads are stored only in the TOS data folder on this NAS. Authentication is on by default: create the first local account in the browser on first visit; there is no preset password and no account is packaged. Keep port 19510 on a trusted LAN only and never expose it to the internet. This package is not affiliated with or endorsed by the YTPTube project (arabcoders).

## Licence

Upstream licence: MIT
(full text in `upstream-LICENSE.txt`). This packaging is not
affiliated with or endorsed by the upstream project; all
trademarks belong to their owners.

## Third-party API disclosure

Third-party API disclosure: YTPTube is a yt-dlp front end, so downloading sends requests to the video sites you ask it to fetch from (YouTube and any other site yt-dlp supports); only the URLs, cookies and options you enter are sent, and only to those sites. At every container start the app would normally download the newest yt-dlp from PyPI (https://pypi.org) and check GitHub for a newer app and yt-dlp version (https://api.github.com/repos/arabcoders/ytptube/releases/latest and https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest), but this package turns both off (YTP_YTDLP_AUTO_UPDATE=false, YTP_CHECK_FOR_UPDATES=false), so the yt-dlp and app versions stay as shipped in the pinned image; turn them back on only if you want the app to self-update. The bundled PO-token provider (bgutil-ytdlp-pot-provider) runs inside the container on localhost port 4416 only and is not published; it contacts YouTube's servers to obtain a proof-of-origin token when a download needs one. By default the UI may fetch a random background picture from https://unsplash.it, https://picsum.photos or https://www.bing.com (Bing daily image) when it loads; set YTP_PICTURES_BACKENDS to change the list. Notifications go out only if you configure them (Apprise or a direct HTTP webhook, both off by default) and then only to the service you configured. No analytics or telemetry are sent by the app itself. Your account, presets, tasks, history and downloads are stored only in the TOS data folder on this NAS. Authentication is on by default: create the first local account in the browser on first visit; there is no preset password and no account is packaged. Keep port 19510 on a trusted LAN only and never expose it to the internet. This package is not affiliated with or endorsed by the YTPTube project (arabcoders).
