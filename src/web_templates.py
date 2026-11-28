"""HTML template renderer for the Web Studio home page."""

from __future__ import annotations

from .config import SAMPLE_SCRIPT
from .style_presets import STYLE_PRESETS


def render_studio_home_html() -> str:
    style_options = "\n".join(
        f'<option value="{k}">{v["name"]}</option>' for k, v in STYLE_PRESETS.items()
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Google 20x Ultra × ChatGPT Plus 极简漫剧工作台</title>
<style>
  :root {{ --bg: #090d16; --panel: #131b2e; --border: #283552; --primary: #6366f1; --green: #10b981; --text: #f8fafc; --muted: #94a3b8; }}
  * {{ box-sizing: border-box; }}
  body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", sans-serif; background: var(--bg); color: var(--text); padding: 28px; }}
  .wrap {{ max-width: 1220px; margin: 0 auto; }}
  .header {{ display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; flex-wrap: wrap; gap: 12px; }}
  .header h1 {{ margin: 0; font-size: 26px; }}
  .sub {{ color: var(--muted); font-size: 14px; margin-top: 4px; }}
  .panel {{ background: var(--panel); border: 1px solid var(--border); border-radius: 16px; padding: 22px; margin-bottom: 20px; }}
  .row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 14px; }}
  label {{ display: block; font-size: 13px; color: var(--muted); margin-bottom: 6px; font-weight: 600; }}
  input, select, textarea {{ width: 100%; background: #0b1120; border: 1px solid var(--border); color: var(--text); border-radius: 10px; padding: 12px; font-size: 14px; }}
  textarea {{ min-height: 150px; resize: vertical; line-height: 1.6; }}
  .big-btn {{ width: 100%; background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%); color: white; border: none; padding: 16px; border-radius: 12px; font-size: 16px; font-weight: 700; cursor: pointer; margin-top: 10px; transition: 0.15s; }}
  .big-btn:hover {{ opacity: 0.94; transform: translateY(-1px); }}
  .action-btn {{ display: inline-block; background: var(--primary); color: #fff; text-decoration: none; border: none; padding: 10px 16px; border-radius: 10px; font-size: 13px; font-weight: 600; cursor: pointer; margin-right: 10px; margin-top: 8px; }}
  .action-btn.green {{ background: var(--green); }}
  .action-btn.secondary {{ background: #1e293b; border: 1px solid var(--border); }}
  #result {{ display: none; }}
  .success-banner {{ background: rgba(16,185,129,0.14); border: 1px solid var(--green); border-radius: 12px; padding: 18px; margin-bottom: 20px; }}
  .stage-grid {{ display: grid; grid-template-columns: 340px 1fr; gap: 22px; align-items: start; }}
  .video-card {{ background: #0b1120; border: 1px solid var(--border); border-radius: 14px; padding: 14px; text-align: center; position: sticky; top: 20px; }}
  .video-card video {{ width: 100%; max-height: 540px; border-radius: 10px; background: #000; }}
  .shot-item {{ background: #0b1120; border: 1px solid #1e293b; border-radius: 12px; padding: 14px; margin-bottom: 12px; display: grid; grid-template-columns: 120px 1fr; gap: 14px; align-items: center; }}
  .shot-thumb {{ width: 120px; height: 213px; object-fit: cover; border-radius: 8px; border: 1px solid var(--border); }}
</style>
</head>
<body>
<div class="wrap">
  <div class="header">
    <div>
      <h1>🎬 Google 20x Ultra × ChatGPT Plus 极简一键漫剧工作台</h1>
      <div class="sub">效率优先 · 前端极简：粘贴小说/剧本 → 点选画风 → 一键全自动产出【多角色真配音 + 9:16竖屏漫剧MP4成片 + 剪映专业版工程包 + 双生态后台投递】</div>
    </div>
  </div>

  <div class="panel">
    <div class="row">
      <div>
        <label>📌 剧集标题（免填自动生成）</label>
        <input id="title" value="第一集_魔帝归来" />
      </div>
      <div>
        <label>🎨 视觉画风（内置 8 大工业级短剧画风母版）</label>
        <select id="style_id">{style_options}</select>
      </div>
    </div>
    <label>📖 粘贴小说章节 / 剧本正文 / 一句话故事梗概（长文自动按黄金前3秒钩子分集）</label>
    <textarea id="script_text">{SAMPLE_SCRIPT}</textarea>
    <button class="big-btn" onclick="generateNow()">⚡ 一键全自动生成有声漫剧成片 + 剪映工程包（无需手工复制）</button>
  </div>

  <div id="result" class="panel"></div>
</div>

<script>
window.previousResultHtml = '';
window.lastOutputDir = '';

function undoGeneration() {{
  if (window.previousResultHtml) {{
    document.getElementById('result').innerHTML = window.previousResultHtml;
  }}
}}

async function dispatchCloudEcosystem() {{
  const btn = document.getElementById('cloud-btn');
  if (!btn) return;
  btn.textContent = '⏳ 正在通过 ego-browser 后台自动投递至 Google Flow (Veo 3) 与 ChatGPT Plus...';
  const res = await fetch('/api/dispatch-cloud', {{
    method: 'POST',
    headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{ output_dir: window.lastOutputDir }})
  }});
  const data = await res.json();
  btn.textContent = data.ok ? '✅ 已在后台投递至 Google 20x Ultra & ChatGPT Plus' : '⚠️ 投递提示：' + (data.error || '');
}}

async function generateNow() {{
  const btn = document.querySelector('.big-btn');
  btn.textContent = '⏳ 正在后台全自动拆解分镜、合成多角色语音、渲染 9:16 竖屏成片与剪映工程...';
  const res = await fetch('/api/generate', {{
    method: 'POST',
    headers: {{'Content-Type': 'application/json'}},
    body: JSON.stringify({{
      title: document.getElementById('title').value,
      style_id: document.getElementById('style_id').value,
      text: document.getElementById('script_text').value
    }})
  }});
  const data = await res.json();
  btn.textContent = '⚡ 一键全自动生成有声漫剧成片 + 剪映工程包（无需手工复制）';
  const box = document.getElementById('result');
  window.previousResultHtml = box.innerHTML;
  box.style.display = 'block';

  const ep = data.episodes ? data.episodes[0] : data;
  const sb = ep.storyboard;
  const paths = ep.paths;
  window.lastOutputDir = paths.output_dir;

  const mp4Url = '/media?path=' + encodeURIComponent(paths.episode_mp4 || '');
  const zipUrl = '/media?path=' + encodeURIComponent(paths.zip_package || '');
  const compareUrl = '/media?path=' + encodeURIComponent(paths.style_comparison_html || '');

  let shotsHtml = sb.shots.map(s => {{
    const imgUrl = '/media?path=' + encodeURIComponent(s.image_path || '');
    const audUrl = '/media?path=' + encodeURIComponent(s.audio_path || '');
    return `
      <div class="shot-item">
        <img class="shot-thumb" src="${{imgUrl}}" alt="${{s.shot_id}}" />
        <div>
          <div style="font-size:15px;font-weight:700;color:#38bdf8;">${{s.shot_id}} (${{s.duration_sec}}s) · ${{s.emotion}} · ${{s.shot_type}}</div>
          <div style="margin:6px 0;color:#cbd5e1;font-size:14px;">🎬 画面：${{s.narrative_beat}}</div>
          <div style="margin:6px 0;color:#fde047;font-size:14px;font-weight:600;">🎙️ ${{s.speaker}}：“${{s.subtitle_text}}”</div>
          <audio controls src="${{audUrl}}" style="height:32px;margin-top:4px;"></audio>
        </div>
      </div>
    `;
  }}).join('');

  box.innerHTML = `
    <div class="success-banner">
      <div style="font-size:17px;font-weight:700;">✅ 全自动漫剧成片与剪映工程已生成！（共 ${{sb.total_shots}} 镜，实测总时长 ${{sb.total_duration_sec}} 秒）</div>
      <div style="margin-top:6px;font-size:13px;color:#cbd5e1;">📂 工程目录：<code>${{paths.output_dir}}</code></div>
      <div>
        <a class="action-btn green" href="${{mp4Url}}" download>⬇️ 一键下载 9:16 漫剧 MP4 成片</a>
        <a class="action-btn" href="${{zipUrl}}" download>📦 一键下载全套剪映工程包 (.zip)</a>
        <a class="action-btn secondary" href="${{compareUrl}}" target="_blank">🎨 查看 8 大画风全景对比</a>
        <button id="cloud-btn" class="action-btn secondary" onclick="dispatchCloudEcosystem()">🚀 后台一键投递 Google Flow (Veo 3) + ChatGPT Plus</button>
        ${{window.previousResultHtml ? '<button class="action-btn secondary" onclick="undoGeneration()">↩️ 一键撤回上一版</button>' : ''}}
      </div>
    </div>
    <div class="stage-grid">
      <div class="video-card">
        <div style="font-weight:700;margin-bottom:8px;color:#a5b4fc;">📱 9:16 竖屏有声漫剧成片预览</div>
        <video controls autoplay src="${{mp4Url}}"></video>
      </div>
      <div>
        ${{shotsHtml}}
      </div>
    </div>
  `;
}}
</script>
</body>
</html>"""
