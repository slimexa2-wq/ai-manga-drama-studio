# ai-manga-drama-studio 架构说明

## 核心模块拓扑 (`src/`)
- `src/config.py`：默认输出路径、视频参数与示例脚本唯一权威源。
- `src/style_presets.py`：8 大画风母版定义。
- `src/storyboard_engine.py` / `src/batch_episode_splitter.py`：剧本分集与分镜拆解纯逻辑。
- `src/tts_synthesizer.py` / `src/sfx_mixer.py` / `src/media_synthesizer.py`：音视频合成管线。
- `src/jianying_draft_exporter.py` / `src/jianying_effects_enricher.py` / `src/studio_packager.py`：剪映工程包导出。
- `src/web_templates.py` / `src/web_studio.py`：Web 工作台 HTML 模板与 HTTP 服务入口。
