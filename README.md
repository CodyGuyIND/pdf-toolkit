# 📄 PDF Toolkit

Free PDF tools with **no upload, no limits, no sign-up, no watermark**.
Everything runs in your browser — your files never leave your device.
(Smallpdf / iLovePDF stop you after 2 files a day. This doesn't.)

## ▶ Watch the tutorial



https://github.com/user-attachments/assets/418c9976-bf83-4d4e-ba26-f817a1a8ff25



## Features

- 🔗 **Merge PDFs** — join many PDFs into one, in your chosen order
- ✂️ **Split PDF** — extract pages by range (`1-3`, `2,4,6`, `5-`)
- 🖼️ **Images to PDF** — JPG/PNG photos become PDF pages
- 📸 **PDF to Images** — every page as a high-quality PNG
- 🔄 **Rotate pages** — all pages or a selected range
- 🔢 **Add page numbers** — `1, 2, 3…`, `Page 1 of 10`, or `- 1 -`
- 📝 **Extract text** — pull all text out, download as `.txt`

## How to use (web)

Open `index.html` in any browser — that's it. No install, no server.
Pick a tool, choose your file, click the button, download the result.

## How to use (Python CLI)

```bash
pip install -r requirements.txt

python pdf_toolkit.py merge a.pdf b.pdf -o merged.pdf
python pdf_toolkit.py split in.pdf --pages 1-3,5 -o part.pdf
python pdf_toolkit.py rotate in.pdf --angle 90 -o rotated.pdf
python pdf_toolkit.py pages in.pdf
```

## Privacy

The web app uses [pdf-lib](https://pdf-lib.js.org/) and
[pdf.js](https://mozilla.github.io/pdf.js/) entirely on your device.
No file is uploaded anywhere, ever.

## Support

Free & open source under the MIT License.
If this helped you, please consider
[supporting / donating via GitHub Sponsors](https://github.com/sponsors/CodyGuyIND) ❤️
