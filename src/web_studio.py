#!/usr/bin/env python3
"""
Zero-Friction One-Click Web Studio & CLI for Google 20x Ultra + ChatGPT Plus Manga Drama Workflow.
Philosophy: Complex backend, ultra-simple 1-click frontend. No login walls, no tedious popups, no manual copy-pasting.
"""

import argparse
import json
import mimetypes
import os
import subprocess
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

from .batch_episode_splitter import split_long_novel_into_episodes
from .config import DEFAULT_OUTPUT_ROOT, SAMPLE_SCRIPT
from .studio_packager import package_project
from .style_presets import STYLE_PRESETS
from .web_templates import render_studio_home_html


class StudioHandler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/media":
            qs = urllib.parse.parse_qs(parsed.query)
            file_path = qs.get("path", [""])[0]
            real_root = os.path.realpath(DEFAULT_OUTPUT_ROOT)
            real_target = os.path.realpath(file_path) if file_path else ""
            if real_target.startswith(real_root) and os.path.isfile(real_target):
                mime, _ = mimetypes.guess_type(real_target)
                self.send_response(200)
                self.send_header("Content-Type", mime or "application/octet-stream")
                self.send_header("Content-Length", str(os.path.getsize(real_target)))
                self.end_headers()
                with open(real_target, "rb") as f:
                    self.wfile.write(f.read())
                return
            self.send_response(404)
            self.end_headers()
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(render_studio_home_html().encode("utf-8"))

    def do_POST(self):
        if self.path == "/api/generate":
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            base_title = body.get("title") or "未命名漫剧"
            style_id = body.get("style_id") or "xianxia"
            text = body.get("text") or SAMPLE_SCRIPT

            episodes_raw = split_long_novel_into_episodes(text)
            results = []
            for idx, ep in enumerate(episodes_raw, start=1):
                ep_title = base_title if len(episodes_raw) == 1 else f"{base_title}_第{idx}集"
                safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in ep_title)[:35]
                out_dir = os.path.join(DEFAULT_OUTPUT_ROOT, safe_name)
                paths, sb = package_project(ep["text"], title=ep_title, style_id=style_id, output_dir=out_dir)
                results.append({"title": ep_title, "storyboard": sb, "paths": paths})

            first = results[0]
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(
                json.dumps(
                    {
                        "ok": True,
                        "storyboard": first["storyboard"],
                        "paths": first["paths"],
                        "episodes": results,
                    },
                    ensure_ascii=False,
                ).encode("utf-8")
            )
            return

        if self.path == "/api/dispatch-cloud":
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8"))
            out_dir = body.get("output_dir") or ""
            sb_json = os.path.join(out_dir, "storyboard.json")
            runner = os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                "scripts",
                "ego_dual_ecosystem_runner.mjs",
            )
            ego_bin = "/Users/wangmini/.local/bin/ego-browser"
            if os.path.exists(sb_json) and os.path.exists(runner) and os.path.exists(ego_bin):
                env = os.environ.copy()
                env["MANGA_STORYBOARD_JSON"] = sb_json
                with open(runner, "rb") as rf:
                    subprocess.Popen(
                        [ego_bin, "nodejs"],
                        stdin=rf,
                        env=env,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"ok": True}).encode("utf-8"))
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": "未找到分镜文件"}).encode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Google 20x Ultra + ChatGPT Plus 一键漫剧工作台")
    sub = parser.add_subparsers(dest="cmd")

    p_run = sub.add_parser("run", help="一键从小说/剧本生成全套有声漫剧成片与剪映工程包")
    p_run.add_argument("--title", default="第一集_魔帝归来", help="剧集标题")
    p_run.add_argument("--style", default="xianxia", choices=list(STYLE_PRESETS.keys()), help="视觉风格")
    p_run.add_argument("--text", default=None, help="直接传入小说/剧本文本")
    p_run.add_argument("--file", default=None, help="从文件读取小说/剧本文本")
    p_run.add_argument("--out", default=None, help="输出目录")

    p_serve = sub.add_parser("serve", help="启动零配置一键漫剧 Web 工作台")
    p_serve.add_argument("--port", type=int, default=8788, help="端口号 (默认 8788)")

    args = parser.parse_args()
    if args.cmd == "serve":
        server = HTTPServer(("127.0.0.1", args.port), StudioHandler)
        print(f"🎬 AI 漫剧极简工作台已启动: http://127.0.0.1:{args.port}")
        server.serve_forever()
    else:
        raw_text = SAMPLE_SCRIPT
        if getattr(args, "file", None) and os.path.exists(args.file):
            with open(args.file, "r", encoding="utf-8") as f:
                raw_text = f.read()
        elif getattr(args, "text", None):
            raw_text = args.text
        title = getattr(args, "title", "第一集_魔帝归来")
        style = getattr(args, "style", "xianxia")
        out_dir = getattr(args, "out", None) or os.path.join(DEFAULT_OUTPUT_ROOT, title)
        paths, sb = package_project(raw_text, title=title, style_id=style, output_dir=out_dir)
        print(
            json.dumps(
                {
                    "ok": True,
                    "total_shots": sb["total_shots"],
                    "total_duration_sec": sb["total_duration_sec"],
                    "paths": paths,
                },
                ensure_ascii=False,
                indent=2,
            )
        )


if __name__ == "__main__":
    main()
