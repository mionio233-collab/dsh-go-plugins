# 社区动态主题适配

商城中的社区主题保留原始项目视觉素材，并通过手机端动态背景层运行。旧示例 `go.sample.mist` 与 `go.sample.forest` 已从目录移除。

| 插件 ID | 来源 | 手机端动态能力 |
| --- | --- | --- |
| `community.wallpaper.engine` | `elysia395/dsh-wallpaper-engine` | 深海鲸鱼立绘、漂浮微光、视频/动态图片/Web 壁纸导入 |
| `community.deep.whale.maid` | `Small-tailqwq/dsh-deep-whale/maid-atelier` | 亮暗双背景、深海气泡 |
| `community.deep.whale.orca` | `Small-tailqwq/dsh-deep-whale/orca-link` | 亮暗双背景、扫描光 |
| `community.beauticode` | `starsstreaming/beautiCode` | Internal/Infernal 双背景、动态雨层 |

用户可导入 MP4、WebM、MOV、GIF、动态 WebP 或包含根目录 `index.html` 的 Web 壁纸 ZIP。导入文件保存在 App 私有目录。Web 壁纸只在离线资源目录中加载，外部导航与远程资源请求会被拦截。

Wallpaper Engine SceneScript/WebWallGL 与 Application 类型依赖桌面引擎或可执行程序，Android 端明确不支持。Deep Whale 的页面级 CSS 整体换肤没有直接注入聊天界面，手机端保留其场景、亮暗配色和动态氛围层。美术素材的 CC BY-NC-SA 4.0 署名与许可文本保留在各插件包内。
