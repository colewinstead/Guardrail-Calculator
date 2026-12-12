# PyInstaller spec for Guardrail calculator with embedded manual PDF
# Build with: pyinstaller guardrail.spec -y

import os
import runpy
from PyInstaller.utils.hooks import collect_data_files, collect_submodules

# Fail before packaging if the selected Python environment lacks PDF dependencies.
# PyInstaller otherwise emits a warning but can still produce a broken executable.
try:
    from matplotlib.mathtext import MathTextParser
except ImportError as exc:
    raise RuntimeError(
        "Matplotlib is required to build Guardrail Calculator. "
        "Run: py -m pip install -r requirements.txt"
    ) from exc

block_cipher = None

app_script = "guardrail_V8.5.py"
app_icon = os.path.join(SPECPATH, "assets", "guardrail.ico")

a = Analysis(
    [app_script],
    pathex=[os.path.abspath(".")],
    binaries=[],
    datas=[
        (app_icon, "assets"),
        ("gr manual.pdf", "."),
        ("GR-4.pdf", "."),
        ("GR-4a.pdf", "."),
        *collect_data_files("matplotlib"),
    ],
    hiddenimports=(
        collect_submodules("pypdf")
        + collect_submodules("ezdxf")
        + [
            "guardrail_pdf_math",
            "matplotlib.font_manager",
            "matplotlib.mathtext",
            "matplotlib.backends.backend_agg",
        ]
    ),
    hookspath=[],
    hooksconfig={"matplotlib": {"backends": ["Agg"]}},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="guardrail-" + runpy.run_path(os.path.join(SPECPATH, "guardrail_design.py"))["APP_VERSION"].lower(),
    debug=False,
    icon=app_icon,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,  # GUI app (Tkinter); set True if you prefer a console window
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    onefile=True,
)
