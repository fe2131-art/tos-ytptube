#!/usr/bin/env python3
"""Rebuild the ytptube TOS packages deterministically into dist/."""
import gzip, hashlib, io, json, re, tarfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
KEY = 'ytptube'; APP_ID = 'ytptube-fe2131art'; VERSION = '2.8.5'
HOST_PORT = 19510; PUBLISHER = 'fe2131-art'
HELP_URL = 'https://github.com/arabcoders/ytptube/blob/v2.8.5/FAQ.md'; OFFICIAL_URL = 'https://github.com/arabcoders/ytptube'
CATEGORY = 'Utilities'
PLATFORMS = ("x86_64", "aarch64")
DISCLOSURE = " Privacy policy: this package stores all application data only in its TOS data folder on this NAS. The packager collects no personal data. Retention period: data is retained only until the user deletes it in the application or uninstalls with data deletion; nothing is retained by the packager. User rights: users can access, correct and delete all of their data at any time through the application and the NAS file manager. Deletion channel: delete the data in the application, remove the app data folder in the NAS file manager, or uninstall with data deletion. Third-party sharing: no data is shared with third parties except as stated in the third-party API disclosure below, and the data actually sent at runtime is limited to what that disclosure states. Security measures: keep the NAS and this application updated, protect the NAS account with a strong password, and use the application on a trusted network as described above. Privacy policy URL: https://github.com/fe2131-art/tos-ytptube#privacy-policy Licence: packaged unmodified from the official upstream Docker image under the MIT licence; the full licence text and attribution are in the public source repository https://github.com/fe2131-art/tos-ytptube (upstream-LICENSE.txt) and all trademarks belong to their owners. Third-party API disclosure: YTPTube is a yt-dlp front end, so downloading sends requests to the video sites you ask it to fetch from (YouTube and any other site yt-dlp supports); only the URLs, cookies and options you enter are sent, and only to those sites. At every container start the app would normally download the newest yt-dlp from PyPI (https://pypi.org) and check GitHub for a newer app and yt-dlp version (https://api.github.com/repos/arabcoders/ytptube/releases/latest and https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest), but this package turns both off (YTP_YTDLP_AUTO_UPDATE=false, YTP_CHECK_FOR_UPDATES=false), so the yt-dlp and app versions stay as shipped in the pinned image; turn them back on only if you want the app to self-update. The bundled PO-token provider (bgutil-ytdlp-pot-provider) runs inside the container on localhost port 4416 only and is not published; it contacts YouTube's servers to obtain a proof-of-origin token when a download needs one. By default the UI may fetch a random background picture from https://unsplash.it, https://picsum.photos or https://www.bing.com (Bing daily image) when it loads; set YTP_PICTURES_BACKENDS to change the list. Notifications go out only if you configure them (Apprise or a direct HTTP webhook, both off by default) and then only to the service you configured. No analytics or telemetry are sent by the app itself. Your account, presets, tasks, history and downloads are stored only in the TOS data folder on this NAS. Authentication is on by default: create the first local account in the browser on first visit; there is no preset password and no account is packaged. Keep port 19510 on a trusted LAN only and never expose it to the internet. This package is not affiliated with or endorsed by the YTPTube project (arabcoders)."
def config_ini(platform):
    cfg = {"id": APP_ID, "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER, "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True, "maxmin": True,
        "width": 0, "height": 0, "help": HELP_URL, "version": VERSION,
        "beta": False, "low_version": "TOS7.0", "category": [CATEGORY],
        "depend": ["DockerEngine"], "relation": ["docker", "DockerEngine"],
        "platform": platform, "official": OFFICIAL_URL,
        "application_type": "docker", "system_id": "", "package": "",
        "compose_project": APP_ID, "user": APP_ID,
        "allow_open_in_mobile": False}
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"
def inject(lang):
    block = DISCLOSURE.replace('"', "'")
    out = []
    for line in lang.splitlines():
        m = re.match(r'^(\s*descript\s*=\s*")(.*)("\s*)$', line)
        if m and "Privacy policy:" not in m.group(2):
            line = m.group(1) + m.group(2) + block + m.group(3)
        else:
            m2 = re.match(r"^(\s*descript\s*=\s*)(\S.*)$", line)
            if m2 and "Privacy policy:" not in m2.group(2):
                line = m2.group(1) + m2.group(2) + block
        out.append(line)
    return "\n".join(out) + ("\n" if lang.endswith("\n") else "")
def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    assert "__PUBLISHER__" in lang
    lang = inject(lang).replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    assert "__APP_ID__" in compose
    compose = compose.replace("__APP_ID__", APP_ID)
    icon = (src / f"{KEY}.svg").read_bytes()
    return {"config.ini": config_ini(platform), f"{APP_ID}.lang": lang,
            f"{APP_ID}.svg": icon, "docker-compose.yml": compose}
def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data); info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""; info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))
def main():
    for platform in PLATFORMS:
        out = ROOT / "dist" / platform
        out.mkdir(parents=True, exist_ok=True)
        tar_path = out / f"{KEY}_{platform}.tar.gz"
        write_tar(tar_path, render_files(platform))
        print(tar_path, hashlib.sha256(tar_path.read_bytes()).hexdigest())
if __name__ == "__main__":
    main()
