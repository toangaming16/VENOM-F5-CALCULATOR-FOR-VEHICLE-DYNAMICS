# ==============================================================================
# Hennessey Venom F5 — 3D Vehicle Dynamics Local Launcher
# Bộ khởi chạy cục bộ Python & Tự động quét mô hình 3D (.glb / .gltf)
# Zero external dependencies — Uses Python Standard Library only!
# Không cần cài thêm thư viện ngoài — Chỉ dùng thư viện chuẩn của Python!
# ==============================================================================

import json
import mimetypes
import os
import socket
import sys
import threading
import urllib.parse
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

# Ensure Vietnamese log output never fails on non-UTF-8 Windows consoles
if sys.stdout is not None and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if sys.stderr is not None and hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

# Ensure script always serves from its own directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = "venom_f5_dynamics_3d.html"

# Register GLB/GLTF MIME types so Three.js GLTFLoader streams cleanly
mimetypes.add_type("model/gltf-binary", ".glb")
mimetypes.add_type("model/gltf+json", ".gltf")
mimetypes.add_type("text/html; charset=utf-8", ".html")


def discover_models(root_dir):
    """
    Scan root_dir and ./models subfolder for .glb / .gltf files.
    Quét thư mục hiện tại và thư mục con ./models để tìm tệp .glb / .gltf.
    Prioritize filenames containing 'venom' or 'f5'.
    """
    found = []
    search_dirs = [root_dir]
    models_sub = os.path.join(root_dir, "models")
    if os.path.isdir(models_sub):
        search_dirs.append(models_sub)

    for folder in search_dirs:
        try:
            for entry in os.listdir(folder):
                if entry.lower().endswith((".glb", ".gltf")):
                    full_path = os.path.join(folder, entry)
                    if not os.path.isfile(full_path):
                        continue
                    rel_path = os.path.relpath(full_path, root_dir).replace("\\", "/")
                    size_mb = os.path.getsize(full_path) / (1024 * 1024)
                    # URL-encode each path segment safely (handles spaces & Unicode)
                    encoded_url = "/" + "/".join(urllib.parse.quote(p) for p in rel_path.split("/"))
                    priority = 0 if ("venom" in entry.lower() or "f5" in entry.lower()) else 1
                    found.append({
                        "name": entry,
                        "path": rel_path,
                        "url": encoded_url,
                        "size_mb": round(size_mb, 3),
                        "_priority": priority,
                    })
        except OSError as exc:
            print(f"[WARN / CẢNH BÁO] Cannot read folder {folder}: {exc}")

    # Sort Venom/F5 files first, then alphabetically
    found.sort(key=lambda item: (item["_priority"], item["name"].lower()))
    for item in found:
        item.pop("_priority", None)
    return found


class VenomSimHandler(SimpleHTTPRequestHandler):
    """Custom HTTP handler with /api/models auto-discovery and no-cache headers."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        # Always disable caching so edited HTML/GLB files reload immediately
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/models":
            models = discover_models(BASE_DIR)
            payload = json.dumps({"models": models, "base_dir": BASE_DIR}, ensure_ascii=False).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return

        if parsed.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        super().do_GET()

    def log_message(self, format_str, *args):
        # Keep console output concise and clean
        msg = format_str % args
        if "/api/models" in msg or ".glb" in msg.lower() or ".gltf" in msg.lower() or HTML_FILE in msg:
            print(f"[HTTP] {msg}")


def find_free_port(preferred=8055):
    """Try preferred port first; otherwise ask OS for an available port."""
    for port in (preferred, 0):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", port))
                return s.getsockname()[1]
            except OSError:
                continue
    return 8055


def main():
    os.chdir(BASE_DIR)
    html_path = os.path.join(BASE_DIR, HTML_FILE)
    if not os.path.isfile(html_path):
        print("=" * 70)
        print(f"[ERROR / LỖI] Missing '{HTML_FILE}' in folder: {BASE_DIR}")
        print(f"Please place '{HTML_FILE}' beside 'run_venom_f5.py' and 'run_venom_f5.bat'.")
        print("=" * 70)
        sys.exit(1)

    models = discover_models(BASE_DIR)
    port = find_free_port(8055)
    url = f"http://127.0.0.1:{port}/{HTML_FILE}"

    print("=" * 70)
    print(" HENNESSEY VENOM F5 — 3D VEHICLE DYNAMICS LAUNCHER (PYTHON)")
    print(" KHỞI CHẠY MÔ PHỎNG ĐỘNG LỰC HỌC Ô TÔ 3D (BILINGUAL EN/VI)")
    print("=" * 70)
    print(f" Folder / Thư mục : {BASE_DIR}")
    print(f" URL / Đường dẫn  : {url}")
    if models:
        print(f" Found {len(models)} 3D model(s) / Tìm thấy {len(models)} mô hình 3D:")
        for idx, m in enumerate(models, 1):
            print(f"   [{idx}] {m['path']} ({m['size_mb']:.2f} MB)")
    else:
        print(" [NOTE / LƯU Ý] No .glb/.gltf file found yet.")
        print("   Drop your .glb file right into this folder & click 'Rescan / Quét'.")
        print("   (Chưa thấy file .glb/.gltf — bỏ file vào thư mục này rồi nhấn Quét.)")
    print("=" * 70)
    print(" Keep this window open while using the app. Press Ctrl+C to exit.")
    print(" Giữ cửa sổ này mở khi đang dùng. Nhấn Ctrl+C để thoát.")
    print("=" * 70)

    server = ThreadingHTTPServer(("127.0.0.1", port), VenomSimHandler)

    # Open browser automatically after server starts
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO / THÔNG BÁO] Shutting down server... / Đang tắt máy chủ...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()