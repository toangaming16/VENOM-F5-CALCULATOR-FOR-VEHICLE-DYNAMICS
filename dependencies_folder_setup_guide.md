================================================================================
HENNESSEY VENOM F5 — 3D VEHICLE DYNAMICS (PYTHON LAUNCHER)
HƯỚNG DẪN CÀI ĐẶT & CẤU TRÚC THƯ MỤC (BILINGUAL EN / VI)
================================================================================

1. REQUIRED LIBRARIES / THƯ VIỆN CẦN CÀI:
   - NONE / KHÔNG CẦN CÀI THÊM GÌ!
   - run_venom_f5.py uses Python Standard Library only
     (http.server, json, mimetypes, os, socket, threading, webbrowser).
   - Requirement: Python 3.8+ (check "Add Python to PATH" during install).

2. FOLDER STRUCTURE / CẤU TRÚC THƯ MỤC:
   venom_f5_dynamics/
     ├── venom_f5_dynamics_3d.html   (Main 3D UI — Solarized Beige / Black / Yellow)
     ├── run_venom_f5.py             (Python local server & /api/models GLB scanner)
     ├── run_venom_f5.bat            (Double-click to launch / Nhấn đúp để chạy)
     ├── lib install.txt             (This file / Tệp hướng dẫn này)
     └── hennessy_venom_f5.glb       (Drop ANY .glb/.gltf file here — auto-loaded!)

3. HOW TO RUN / CÁCH CHẠY:
   - Put all files above into the same folder.
   - Put your .glb / .gltf file in the same folder (or inside ./models/).
   - Double-click: run_venom_f5.bat
   - Browser opens automatically and auto-loads the .glb model!

4. SCALE & WHEEL ALIGNMENT CHECK / TỰ KIỂM TRA TỈ LỆ & VỊ TRÍ BÁNH:
   - Drag the "GLB Scale / Tỉ lệ GLB" slider (or use - / + buttons).
   - The Alignment Check panel updates ΔWB, ΔzF/ΔzR, Δy (mm) in real time.
   - Click "Auto-Snap Scale / Tự căn tỉ lệ (0mm)" to match target wheelbase l.
   - Or click "Sync l to GLB / Cập nhật l theo GLB" if you want physics l = GLB.
   - Fine-tune Shell Y, Shell Z, and Track Width if needed.

5. NOTE ON INTERNET / LƯU Ý KẾT NỐI MẠNG:
   - Three.js, Tailwind CSS, and GLTFLoader load from CDN, so keep internet on.
   - If your .glb uses Draco compression, DRACOLoader also downloads from CDN.