# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['Run.py'],
    pathex=[],
    binaries=[],
    datas=[('/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/site-packages/tkinterdnd2', 'tkinterdnd2'), ('F1_sim.txt', '.'), ('P_singele_snpindex.py', '.'), ('P_snpindex.py', '.'), ('PF_singele_snpindex.py', '.'), ('PF_snpindex.py', '.'), ('PP_singele_snpindex.py', '.'), ('PP_snpindex.py', '.'), ('PPF_singele_snpindex.py', '.'), ('PPF_snpindex.py', '.')],
    hiddenimports=['tkinterdnd2', 'pandas', 'numpy'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='QTL-seq_GUI_ver1_02',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['QTL_seq_GUI.icns'],
)
app = BUNDLE(
    exe,
    name='QTL-seq_GUI_ver1_02.app',
    icon='QTL_seq_GUI.icns',
    bundle_identifier=None,
)
