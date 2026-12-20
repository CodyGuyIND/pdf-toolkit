#!/usr/bin/env python3
"""PDF Toolkit CLI — merge, split, rotate PDFs and inspect pages.

Usage:
  python pdf_toolkit.py merge a.pdf b.pdf -o merged.pdf
  python pdf_toolkit.py split in.pdf --pages 1-3,5 -o part.pdf
  python pdf_toolkit.py rotate in.pdf --angle 90 [--pages 1,3] -o out.pdf
  python pdf_toolkit.py pages in.pdf
"""
import argparse
import sys

from pypdf import PdfReader, PdfWriter


def parse_range(spec, total):
    """'1-3,5,7-' -> sorted unique 0-based page indexes."""
    if not spec:
        return list(range(total))
    out = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, _, b = part.partition("-")
            start = int(a) if a else 1
            end = int(b) if b else total
            out.update(i - 1 for i in range(start, end + 1) if 1 <= i <= total)
        else:
            n = int(part)
            if 1 <= n <= total:
                out.add(n - 1)
    return sorted(out)


def cmd_merge(args):
    writer = PdfWriter()
    pages = 0
    for path in args.inputs:
        reader = PdfReader(path)
        for page in reader.pages:
            writer.add_page(page)
            pages += 1
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"Merged {len(args.inputs)} PDFs, {pages} pages -> {args.output}")


def cmd_split(args):
    reader = PdfReader(args.input)
    idx = parse_range(args.pages, len(reader.pages))
    if not idx:
        sys.exit("No valid pages in that range.")
    writer = PdfWriter()
    for i in idx:
        writer.add_page(reader.pages[i])
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"Extracted pages {[i + 1 for i in idx]} -> {args.output}")


def cmd_rotate(args):
    reader = PdfReader(args.input)
    idx = set(parse_range(args.pages, len(reader.pages)))
    writer = PdfWriter()
    for i, page in enumerate(reader.pages):
        if i in idx:
            page.rotate(args.angle)
        writer.add_page(page)
    with open(args.output, "wb") as f:
        writer.write(f)
    print(f"Rotated {len(idx)} page(s) by {args.angle} degrees -> {args.output}")


def cmd_pages(args):
    reader = PdfReader(args.input)
    print(f"{args.input}: {len(reader.pages)} page(s)")
    for i, page in enumerate(reader.pages, 1):
        box = page.mediabox
        print(f"  page {i}: {float(box.width):.0f} x {float(box.height):.0f} pt, "
              f"rotation {page.rotation}")


def main():
    ap = argparse.ArgumentParser(description="PDF Toolkit — merge / split / rotate / pages")
    sub = ap.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("merge", help="merge PDFs in order")
    m.add_argument("inputs", nargs="+")
    m.add_argument("-o", "--output", default="merged.pdf")
    m.set_defaults(fn=cmd_merge)

    s = sub.add_parser("split", help="extract a page range")
    s.add_argument("input")
    s.add_argument("--pages", required=True, help="e.g. 1-3,5 or 5-")
    s.add_argument("-o", "--output", default="split.pdf")
    s.set_defaults(fn=cmd_split)

    r = sub.add_parser("rotate", help="rotate pages")
    r.add_argument("input")
    r.add_argument("--angle", type=int, choices=[90, 180, 270], default=90)
    r.add_argument("--pages", default="", help="e.g. 1,3-5 (empty = all)")
    r.add_argument("-o", "--output", default="rotated.pdf")
    r.set_defaults(fn=cmd_rotate)

    p = sub.add_parser("pages", help="show page count, sizes, rotation")
    p.add_argument("input")
    p.set_defaults(fn=cmd_pages)

    args = ap.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
