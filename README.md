<p align="center">
  <b>DSHarness Go 插件广场</b> · 液态玻璃材质 · 像素桌宠 · 思考动效 · 动态壁纸 · AI 技能
</p>

<p align="center">
  <a href="https://github.com/mionio233-collab/dsharness-go/releases/latest"><img alt="DSHarness Go v1.1.0+" src="https://img.shields.io/badge/DSHarness%20Go-v1.1.0%2B-0EA5E9?style=flat-square&logo=android&logoColor=white&labelColor=1E293B"></a>
  <a href="docs/FORMAT.md"><img alt="Plugin Schema v2" src="https://img.shields.io/badge/Schema-v1%20%2F%20v2%20Liquid%20Glass-2563EB?style=flat-square&labelColor=1E293B"></a>
  <a href="https://github.com/topics/dsh-go-plugin"><img alt="Topic dsh-go-plugin" src="https://img.shields.io/badge/Topic-dsh--go--plugin-6366F1?style=flat-square&logo=github&logoColor=white&labelColor=1E293B"></a>
</p>

# DSHarness Go 插件广场

为 **[DSHarness Go](https://github.com/mionio233-collab/dsharness-go)**（Android 客户端）提供官方与社区插件的公开目录，支持 **Liquid Glass v2 玻璃材质预设、四态像素桌宠（含桌面悬浮）、思考状态动效、动态主题/壁纸与本机 AI 技能**。

**[发现社区插件](https://github.com/topics/dsh-go-plugin) · [提交插件](https://github.com/mionio233-collab/dsh-go-plugins/issues/new?template=submit-plugin.yml) · [开发与发布指南](CONTRIBUTING.md) · [插件格式文档](docs/FORMAT.md)**

---

## 在手机上一键安装

1. 打开 **DSHarness Go** → 左侧栏 **「插件」**（默认已接入本广场目录，无需手动配置）。
2. 如需自定义或恢复默认目录，在「发现 → 目录设置」中填写：

```text
https://raw.githubusercontent.com/mionio233-collab/dsh-go-plugins/refs/heads/main/dsh-go-catalog.json
```

3. 选择插件 → **查看与安装** → 确认后在 **「已安装」** 页启用即可生效；也可下载下方 `.dshgo.json` 文件通过「从文件安装」导入。

> 液态玻璃 `glassPreset` 与输入栏快捷胶囊 `composerChips`（`schemaVersion = 2`）及四态桌宠「App 外显示」需要 **DSHarness Go v1.1.0+**（`versionCode >= 10100`）。本仓库仅分发声明式插件包，不提供 Android APK。

---

## 收录插件目录

| 插件 | 分类 | 核心能力 | Schema | 下载 |
| --- | --- | --- | --- | --- |
| **极光液态玻璃 · Liquid Aurora** | 液态玻璃 · 主题 | 自定义折射率 / 磨砂度 / 边缘高光色 + 输入栏开发快捷胶囊 | v2 | [插件包](plugins/liquid-aurora.dshgo.json?raw=true) |
| **Deepy 小鲸鱼 · 桌宠** | 宠物 | 敲代码 / 完成空翻 / 等你确认 / 睡觉四态互动 + 支持桌面悬浮 | v2 | [插件包](plugins/deepy-whale-pet.dshgo.json?raw=true) |
| **鲸娘 · 像素桌宠** | 宠物 | 全状态像素精灵互动与挠痒反馈 + 支持桌面悬浮 | v2 | [插件包](plugins/whale-girl-pet.dshgo.json?raw=true) |
| **蓝色大肥鱼干饭中** | 思考 | 159 帧流畅思考动效与实时计时扫描 | v1 | [插件包](plugins/blue-fat-fish-rice.dshgo.json?raw=true) |
| **DSH Pet · 鲸鱼娘** | 宠物 | 原版精灵图、Live2D、喂食亲密度与陪伴成长 | v1 | [插件包](plugins/dsh-pet.dshgo.json?raw=true) |
| **小鲸鱼余额挂件** | 宠物 | 贴边悬浮鲸鱼娘 + 逐轮用量估算与 DeepSeek 官方余额刷新 | v1 | [插件包](plugins/balance-whale.dshgo.json?raw=true) |
| **Wallpaper Engine · 深海鲸鱼** | 背景 | 鲸鱼立绘与漂浮微光，支持导入 MP4 / GIF / WebP / 离线 Web 壁纸 | v1 | [插件包](plugins/wallpaper-engine.dshgo.json?raw=true) |
| **深海女仆工坊** | 主题 · 背景 | 日/夜场景与金色强调，随深海气泡动态变化 | v1 | [插件包](plugins/deep-whale-maid.dshgo.json?raw=true) |
| **虎鲸链路 · ORCA LINK** | 主题 · 背景 | 亮色机能与暗色治愈场景，含扫描光与动态媒体入口 | v1 | [插件包](plugins/deep-whale-orca.dshgo.json?raw=true) |
| **beautiCode · Internal / Infernal** | 主题 · 背景 | 日/夜双主题与动态雨层，支持视频与 Web 壁纸 | v1 | [插件包](plugins/beauticode.dshgo.json?raw=true) |

### 原作者与素材归属

本广场部分适配插件致谢以下社区项目，各 `.dshgo.json` 包内均完整保留原作者、出处与许可声明：
[ccch1mneyyy/dsh-go](https://github.com/ccch1mneyyy/dsh-go)、[zhu1090093659/dsh-pet](https://github.com/zhu1090093659/dsh-pet)、[MeteorNOX/DeepSeek-Balance-Whale-Widget](https://github.com/MeteorNOX/DeepSeek-Balance-Whale-Widget)、[elysia395/dsh-wallpaper-engine](https://github.com/elysia395/dsh-wallpaper-engine)、[Small-tailqwq/dsh-deep-whale](https://github.com/Small-tailqwq/dsh-deep-whale)、[starsstreaming/beautiCode](https://github.com/starsstreaming/beautiCode)。详见 [社区宠物适配](docs/COMMUNITY-PETS.md) 与 [社区动态主题适配](docs/COMMUNITY-THEMES.md)。

---

## `schemaVersion = 2` 液态玻璃插件示例

插件开发者现可通过声明式 `glassPreset` 与 `composerChips` 自定义 App 的液态玻璃光学参数与输入栏快捷胶囊（无需原生代码）：

```json
{
  "schemaVersion": 2,
  "id": "your.handle.my-glass",
  "name": "冰川琉璃预设",
  "version": 1,
  "author": "Your Name",
  "minAppVersion": 10100,
  "glassPreset": {
    "variant": "clear",
    "ior": 1.48,
    "refraction": 0.72,
    "frost": 0.42,
    "blurDp": 26.0,
    "rimLight": "#FFFFFF",
    "rimDark": "#9ED3FF",
    "tintLight": "#F2F8FF",
    "tintDark": "#122038"
  },
  "composerChips": [
    { "label": "代码审查", "prompt": "请审查当前变更：", "icon": "code" }
  ]
}
```

---

## 开发者发布与收录

1. **在自己的仓库独立发布**：使用本仓库模板创建公开仓库 → 放入 `plugins/*.dshgo.json` → 运行 `scripts/publish-go-plugins.py` 生成 `dsh-go-catalog.json` → 为仓库添加 Topic **`dsh-go-plugin`**，即可在 App「更多社区插件」中被发现。
2. **向官方广场投稿**：提交 [收录申请 Issue](https://github.com/mionio233-collab/dsh-go-plugins/issues/new?template=submit-plugin.yml) 或 Pull Request，合并后 GitHub Actions 将自动校验并重新生成带 SHA-256 校验的 `dsh-go-catalog.json`。
