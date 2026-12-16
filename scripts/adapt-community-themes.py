"""Package pinned community themes as Android dynamic-background manifests."""
import base64
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACTS = ROOT / ".artifacts"
OUT = ROOT / "plugins"


def read(path):
    return path.read_text(encoding="utf-8")


def image_base64(path):
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    assert len(encoded) <= 3 * 1024 * 1024, f"{path.name} exceeds Android image limit"
    return encoded


def commit(repo):
    return subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()


def package(filename, plugin):
    plugin.update(schemaVersion=1, version=1, minAppVersion=10009)
    text = json.dumps(plugin, ensure_ascii=False, indent=2) + "\n"
    assert len(text.encode("utf-8")) <= 4 * 1024 * 1024, f"{filename} exceeds 4 MB"
    assert len(plugin.get("licenseNotice", "")) <= 30000, f"{filename} license notice is too large"
    (OUT / filename).write_text(text, encoding="utf-8")


wallpaper = ARTIFACTS / "upstream-wallpaper-engine"
wallpaper_commit = commit(wallpaper)
package("wallpaper-engine.dshgo.json", {
    "id": "community.wallpaper.engine",
    "name": "Wallpaper Engine · 深海鲸鱼",
    "author": "elysia395 / contributors",
    "sourceUrl": "https://github.com/elysia395/dsh-wallpaper-engine",
    "description": "保留项目鲸鱼立绘与漂浮微光，并提供手机端动态媒体入口。可导入 MP4、WebM、GIF、动态 WebP 或离线 Web 壁纸 ZIP；SceneScript 与桌面 Application 类型会明确拒绝。",
    "licenseNotice": f"来源：elysia395/dsh-wallpaper-engine @ {wallpaper_commit}\n"
        "Android 适配：使用项目原始鲸鱼立绘作为默认动态主题，新增本地动态媒体与 Web 壁纸导入。未运行或重新许可 Wallpaper Engine 桌面本体。\n\n"
        + read(wallpaper / "LICENSE"),
    "theme": {"lightAccent": "#2378D8", "darkAccent": "#72C7FF"},
    "background": {
        "lightColor": "#EAF5FF", "darkColor": "#081727",
        "imageBase64": image_base64(wallpaper / "assets/mascot/rope-whale-source-1024x1536.png"),
        "opacity": 0.24, "motion": "drift", "allowLocalMedia": True,
    },
})

deep = ARTIFACTS / "upstream-deep-whale"
deep_commit = commit(deep)
maid = deep / "maid-atelier"
maid_notice = read(maid / "NOTICE") + "\n\n" + read(maid / "LICENSE-ARTWORK")
package("deep-whale-maid.dshgo.json", {
    "id": "community.deep.whale.maid",
    "name": "深海女仆工坊",
    "author": "Small-tailqwq / 上善 / ZipZipPipe",
    "sourceUrl": "https://github.com/Small-tailqwq/dsh-deep-whale/tree/main/maid-atelier",
    "description": "保留深海女仆工坊的日/夜场景与金色强调，加入深海气泡动态层。支持导入自己的动态媒体；美术素材按原项目 CC BY-NC-SA 4.0 非商业条款分发。",
    "licenseNotice": f"来源：Small-tailqwq/dsh-deep-whale @ {deep_commit}，maid-atelier。\n"
        "Android 适配保留原始日/夜背景和署名链，未将美术重新许可。\n\n" + maid_notice,
    "theme": {"lightAccent": "#A58145", "darkAccent": "#E5C988"},
    "background": {
        "lightColor": "#EDE8F6", "darkColor": "#08132C",
        "imageBase64": image_base64(maid / "assets/maid-atelier-palace-day-v4.webp"),
        "imageBase64Dark": image_base64(maid / "assets/maid-atelier-palace-night-v4.webp"),
        "opacity": 0.31, "motion": "bubbles", "allowLocalMedia": True,
    },
})

orca = deep / "orca-link"
orca_notice = read(orca / "NOTICE") + "\n\n" + read(orca / "LICENSE-ARTWORK")
package("deep-whale-orca.dshgo.json", {
    "id": "community.deep.whale.orca",
    "name": "虎鲸链路 · ORCA LINK",
    "author": "Small-tailqwq / 上善",
    "sourceUrl": "https://github.com/Small-tailqwq/dsh-deep-whale/tree/main/orca-link",
    "description": "保留虎鲸链路亮色机能与暗色治愈场景，加入扫描光和动态媒体入口。支持 MP4、动态图片与 Web 壁纸；美术素材沿用原项目 CC BY-NC-SA 4.0。",
    "licenseNotice": f"来源：Small-tailqwq/dsh-deep-whale @ {deep_commit}，orca-link。\n"
        "Android 适配保留原始亮/暗背景与署名链，未将美术重新许可。\n\n" + orca_notice,
    "theme": {"lightAccent": "#086CFF", "darkAccent": "#73AAFF"},
    "background": {
        "lightColor": "#F2F6FC", "darkColor": "#07101F",
        "imageBase64": image_base64(orca / "assets/light-active-concept-v3.webp"),
        "imageBase64Dark": image_base64(orca / "assets/dark-active-v2.webp"),
        "opacity": 0.28, "motion": "scan", "allowLocalMedia": True,
    },
})

beauty = ARTIFACTS / "upstream-beauticode"
beauty_commit = commit(beauty)
package("beauticode.dshgo.json", {
    "id": "community.beauticode",
    "name": "beautiCode · Internal / Infernal",
    "author": "starsstreaming / beautiCode contributors",
    "sourceUrl": "https://github.com/starsstreaming/beautiCode",
    "description": "保留 Internal 与 Infernal 的日/夜背景及动态雨层，并提供手机端视频、GIF、动态 WebP 和 Web 壁纸导入。不会执行桌面 CDP 注入。",
    "licenseNotice": f"来源：starsstreaming/beautiCode @ {beauty_commit}\n"
        "Android 适配使用项目自带 Internal/Infernal 背景并提供动态媒体层，不包含桌面进程注入。\n\n"
        + read(beauty / "LICENSE") + "\n\n" + read(beauty / "assets/themes/internal-beyond/NOTICE.md"),
    "theme": {"lightAccent": "#4A78B8", "darkAccent": "#E09178"},
    "background": {
        "lightColor": "#F7F4F1", "darkColor": "#120E15",
        "imageBase64": image_base64(beauty / "assets/themes/internal-beyond/bg-internal.jpg"),
        "imageBase64Dark": image_base64(beauty / "assets/themes/internal-beyond/bg-infernal.jpg"),
        "opacity": 0.34, "motion": "rain", "allowLocalMedia": True,
    },
})

print("Generated four pinned dynamic Android theme packages.")
