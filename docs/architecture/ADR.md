# ai-manga-drama-studio 架构决策记录 (ADR)

## ADR-001: Web 模板与配置抽离
- **决策**：将 `src/web_studio.py` 内嵌 HTML 抽离至 `src/web_templates.py`，将配置常量抽离至 `src/config.py`，并保持 `render_studio_home_html`、`StudioHandler`、`main` 对外导出契约不变。

## ADR-002: 消除静默 `except ...: pass`
- **决策**：将 `src/` 中 5 处静默 `except ...: pass` 及 `ultra_modules/hub.py` 中的吞错替换为显式日志记录（`logging`），并通过 `scripts/arch_check.py` 防回归。

## ADR-003: `ultra_modules/` 待确认边界
- **决策**：保留 `ultra_modules/` 140 个扩展模块并加固 `hub.py`，其最终归档或拆库方案待产品拍板。
