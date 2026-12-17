# Third-party notices

Research Studio Skills contains original workflow text, examples and helper code. [Source acknowledgements](docs/SOURCES.md) identify external design references and Git blob IDs. Those projects remain under their respective terms. No third-party skill package, article, model weight or runtime is bundled.

Optional dependencies are obtained separately. Review [pdfplumber](https://github.com/jsvine/pdfplumber), [python-docx](https://github.com/python-openxml/python-docx), [openpyxl](https://openpyxl.readthedocs.io/en/stable/), [python-pptx](https://python-pptx.readthedocs.io/en/latest/), [Pillow](https://github.com/python-pillow/Pillow), [ReportLab](https://www.reportlab.com/opensource/) and [Tesseract](https://github.com/tesseract-ocr/tesseract) for licensing and installation details.

The original code, skill text, examples and documentation in this release use the [MIT License](LICENSE). Retain the copyright and permission notice in substantial copies. Each individual archive includes LICENSE. Third-party publications, websites, datasets, trademarks and dependencies keep their own terms. Product names identify compatible hosts. No affiliation or endorsement is implied.

## Optional media tools

The [media dependencies](requirements-media.txt) are PyAV, imageio-ffmpeg, NumPy and Pillow. FFmpeg builds and enabled codecs can have different licensing terms. Check the exact build and redistribution rights before shipping binaries. No third-party media, pretrained voices, Blender installation or encoder binary is included in the repository. See [method references](docs/SOURCES.md#documentary-production).

## Open-source dependency scope

The core Markdown and native HTML scanner have no external package imports. The installer and local screening utilities use the Python standard library. The optional directly declared dependencies below are installed separately. This inventory describes the upstream projects. It is not a license audit of every binary, version, transitive dependency or model.

| Optional package | Upstream license family |
|---|---|
| pdfplumber, python-docx, openpyxl, python-pptx | MIT |
| ReportLab | BSD-style |
| Pillow | MIT-CMU / historical PIL terms |
| PyAV, NumPy | BSD-3-Clause |
| imageio-ffmpeg | BSD-2-Clause for the wrapper |
| FFmpeg and codecs | Build-dependent LGPL or GPL terms. Use an open-source build without nonfree components. Review the binary and codec notices separately. |

Consult the [package and license references](docs/SOURCES.md#html-search-and-software-terms). The project does not redistribute executables. Host applications, models and search websites are external to the distribution. Linking a paper, collection or manual does not relicense it. Do not assume that every entry in a third-party directory is open source.

## Reference-only sources and individual packages

See the [rights review](docs/ATTRIBUTION.md) and [file-level evidence](docs/source-register.csv). The cited competitive research snapshot and roadmap planning sources from [Product Manager Skills](https://github.com/deanpeters/Product-Manager-Skills/blob/main/LICENSE) are CC BY-NC-SA 4.0. Their files are excluded. Use of those references does not extend the project MIT grant to them. Distinguish adaptations from independent works in a collection. Review the [license text](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en) for the separate noncommercial and ShareAlike conditions.

Each installed workflow and exported ZIP includes the original project LICENSE and a references/credits.md file. File-specific declarations and upstream notices may differ from project summaries. K-Dense, NVIDIA, MapLibre and Kalaris warrant component-level review. Check current rights before any new incorporation. No external publication, method reference or license link implies endorsement or automatic reuse rights.
