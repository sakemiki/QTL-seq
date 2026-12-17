# QTL-seq GUI ver. 1.02

[![GitHub release](https://img.shields.io/github/v/release/sakemiki/QTL-seq.svg)](https://github.com/sakemiki/QTL-seq/releases)

<img src="images/logo.png" width="200" alt="QTL-seq GUI logo">

QTL-seq GUI is an application for QTL-seq analysis from BAM files. It is available for macOS and Windows (WSL).

> [!NOTE]
> **CUI version:** a command-line (CUI) version is not included in this repository.
> To use the CUI version (for example, on Linux or a server), please download it from **[https://github.com/YuSugihara/QTL-seq](https://github.com/YuSugihara/QTL-seq)**.

This repository contains:

| Item | Location |
| --- | --- |
| macOS application | [Releases](https://github.com/sakemiki/QTL-seq/releases/latest) → `QTL-seq_GUI_ver1_02_mac.zip` |
| Windows (WSL) application | [Releases](https://github.com/sakemiki/QTL-seq/releases/latest) → `QTL-seq_GUI_ver1_02_windows.zip` |
| Source code | `src/` |
| Test data | `test_data/` |
| User manual | [Releases](https://github.com/sakemiki/QTL-seq/releases/latest) → `QTL-seq_GUI_Manual.pdf` |

## Contents

- [Requirements](#requirements)
- [macOS](#macos)
- [Windows (WSL)](#windows-wsl)
- [Test data](#test-data)
- [Source code](#source-code)
- [Usage and contact](#usage-and-contact)

---

## Requirements

QTL-seq GUI uses [SAMtools](http://www.htslib.org/download/) and [BCFtools](http://www.htslib.org/download/). Their paths are entered in the GUI.

| Version | Requirements |
| --- | --- |
| macOS | Install SAMtools and BCFtools separately. Python is not needed (it is bundled in the application). |
| Windows (WSL) | Windows 10 (21H2 or later) or Windows 11 with WSL 2 and Ubuntu. SAMtools and BCFtools are installed by `install.sh`. |
| Running from source | Python 3.12 and the packages in `requirements.txt` |

Input BAM files must be sorted, and each BAM file needs its index file (`.bam.bai`) in the same folder.

---

## macOS

1. Download **[QTL-seq_GUI_ver1_02_mac.zip](https://github.com/sakemiki/QTL-seq/releases/latest/download/QTL-seq_GUI_ver1_02_mac.zip)**.
2. Double-click the ZIP file to extract it.
3. Move `QTL-seq_GUI_ver1_02.app` to any folder you like (e.g., **Applications**).
4. Double-click `QTL-seq_GUI_ver1_02.app` to start it.

> [!NOTE]
> **If macOS blocks the app** ("the developer cannot be verified" or "the app is damaged"):
>
> - Go to **System Settings → Privacy & Security**, find the message about `QTL-seq_GUI_ver1_02`, and click **Open Anyway**.
> - If that does not work, run the following in **Terminal** in the folder containing the app, then open it again:
>
>   ```bash
>   xattr -cr QTL-seq_GUI_ver1_02.app
>   ```

---

## Windows (WSL)

On Windows, QTL-seq GUI runs on **WSL**, a feature built into Windows. WSL is required because SAMtools and BCFtools are not distributed as Windows applications. After installation, the application is started by double-clicking `QTL-seq_GUI.exe`.

`QTL-seq_GUI_ver1_02_windows.zip` contains:

| File | Description |
| --- | --- |
| `QTL-seq_GUI.exe` | Launcher. Double-click to start QTL-seq GUI. |
| `QTL-seq_GUI.vbs` | Alternative launcher (use only if the `.exe` is blocked). |
| `QTL-seq_GUI_ver1_02_windows` | QTL-seq GUI application (runs in WSL). |
| `install.sh` | Installer (installs SAMtools, BCFtools and QTL-seq GUI in WSL). |
| `README.md` | Instructions for the Windows version. |

### Step 1. Install WSL

1. Open **PowerShell** as administrator and run the following command, then restart your PC:

   ```powershell
   wsl --install
   ```

   If WSL is already installed, run `wsl --update` instead.

2. After restarting, **Ubuntu** opens automatically (or open it from the Start menu). Set a user name and password when prompted.

### Step 2. Install QTL-seq GUI

1. Download **[QTL-seq_GUI_ver1_02_windows.zip](https://github.com/sakemiki/QTL-seq/releases/latest/download/QTL-seq_GUI_ver1_02_windows.zip)**.
2. Before extracting the ZIP file, right-click it, select **Properties**, check **Unblock** at the bottom of the dialog, and click **OK**.
3. Extract the ZIP file (for example, to the Downloads folder).
4. Open **Ubuntu**, move to the extracted folder and run `install.sh`. Enter your Ubuntu password when asked. For example, if the folder was extracted to `C:\Users\<YourName>\Downloads\QTL-seq_GUI_ver1_02_windows`:

   ```bash
   cd /mnt/c/Users/<YourName>/Downloads/QTL-seq_GUI_ver1_02_windows
   bash install.sh
   ```

### Step 3. Launch

Double-click `QTL-seq_GUI.exe`. The launcher can be placed anywhere (for example, on the Desktop).

> [!NOTE]
> **If Windows shows "Windows protected your PC"** (the launcher is not digitally signed), click **More info** and then **Run anyway**.
> If `QTL-seq_GUI.exe` is blocked by the security policy of your organization, double-click `QTL-seq_GUI.vbs` instead.

### Specifying file paths

QTL-seq GUI runs inside WSL, so file paths are written in the Linux format. Files on the Windows drive `C:\` are under `/mnt/c/`. Files can also be selected with the **Browse** buttons.

| Item | Example |
| --- | --- |
| SAMtools | `/usr/bin/samtools` |
| BCFtools | `/usr/bin/bcftools` |
| BAM file (`C:\Users\<YourName>\Desktop\P1.bam`) | `/mnt/c/Users/<YourName>/Desktop/P1.bam` |
| Output folder (`C:\Users\<YourName>\Desktop`) | `/mnt/c/Users/<YourName>/Desktop` |

To uninstall, delete `QTL-seq_GUI.exe` and the extracted folder, and run `rm -r ~/QTLseqGUI` in Ubuntu.

---

## Test data

`test_data/` contains a small dataset for checking that the software works.

| File | Description |
| --- | --- |
| `test_refarence.fasta`, `test_refarence.fasta.fai` | Reference sequence (3 chromosomes) and its index |
| `P1.sort.bam`, `P2.sort.bam`, `F1.sort.bam` | Parent 1, parent 2, and F1 |
| `Abulk.sort.bam`, `Bbulk.sort.bam` | Bulk A and bulk B |
| `*.bam.bai` | BAM index files |

To try it, select these files in the GUI with filter pattern `P1 , P2 , F1` (or `P1 , P2`), bulk `double`, and bulk type `F2`.

Plots are written to `result/` and tables (SNP-index, confidence intervals, peak regions) to `txt/` in the output folder.

---

## Source code

The source code corresponding to QTL-seq GUI ver. 1.02 is in `src/`. The distributed macOS and Windows (WSL) applications were built from these files.

| File(s) | Description |
| --- | --- |
| `Run.py` | Main program of the GUI version. Start the GUI from this file. |
| `P_*.py`, `PP_*.py`, `PF_*.py`, `PPF_*.py` | Analysis modules for each parental/F1 sample combination (BAM splitting, VCF generation, SNP-index calculation, confidence intervals, peak detection, plotting). Files containing `singele` are used for single-bulk analysis. |
| `bam_*.py`, `make_vcf*.py`, `average*.py`, `confidence_interval.py`, `peak.py`, `plot.py`, `snp_sim.py`, `figure_legend*.py`, `move.py`, `Run_*.py` | Shared analysis and helper modules. |
| `make_sim.py` | Creates the simulated SNP-index table (`F2_<n>_sim.txt`, `BC1F1_<n>_sim.txt` or `RIL_<n>_sim.txt`) used for the confidence intervals, only for the selected population type and bulk size (1–1000 individuals), at the start of each analysis. |
| `F1_sim.txt` | Simulated SNP-index range expected for a heterozygous F1 (used by the F1 filter). |
| `color.txt` | List of color names available for plots. |
| `QTL-seq_GUI_ver1_02.spec`, `build.sh`, `QTL_seq_GUI.icns` | PyInstaller build files and application icon. |

### Running the GUI from source

```bash
pip3 install -r requirements.txt
cd src
python3 Run.py
```

### Building the macOS application

The macOS application was built with Python 3.12 and PyInstaller 6.10.0 on macOS 15 (Apple silicon).

```bash
pip3 install -r requirements.txt
cd src
bash build.sh
```

The built application is written to `src/dist/`.
`build.sh` and `QTL-seq_GUI_ver1_02.spec` refer to the `tkinterdnd2` package at
`/Library/Frameworks/Python.framework/Versions/3.12/lib/python3.12/site-packages/tkinterdnd2`.
If your Python is installed elsewhere, change this path to the location shown by:

```bash
python3 -c "import tkinterdnd2, os; print(os.path.dirname(tkinterdnd2.__file__))"
```


---

## Usage and contact

See **[QTL-seq_GUI_Manual.pdf](https://github.com/sakemiki/QTL-seq/releases/latest/download/QTL-seq_GUI_Manual.pdf)** for how to use the tool and for details on the settings and output files.
For bug reports or requests, please use [Issues](https://github.com/sakemiki/QTL-seq/issues) or submit a Pull Request.
