"""Build and verify synthetic local MarkItDown fixtures with standard file formats."""

import argparse
import hashlib
import importlib.metadata
import io
import json
from pathlib import Path
import subprocess
import sys
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

from openpyxl import Workbook, load_workbook
from openpyxl.chart import BarChart, Reference
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches


TITLE = "合成运动数据"
MISSING = "缺失检测"
SCAN_TEXT = "ImageOnlyScanToken"
NAMESPACES = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_word(path):
    """Write a genuine OOXML package with a styled heading and merged table cells."""
    types = """<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
      <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
      <Default Extension="xml" ContentType="application/xml"/>
      <Override PartName="/word/document.xml"
        ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
      <Override PartName="/word/styles.xml"
        ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
      </Types>"""
    root_rels = """<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
      <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument"
        Target="word/document.xml"/></Relationships>"""
    style_rels = """<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
      <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles"
        Target="styles.xml"/></Relationships>"""
    styles = """<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
      <w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/></w:style>
      </w:styles>"""
    document = f"""<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
      <w:body>
        <w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr><w:r><w:t>{TITLE}</w:t></w:r></w:p>
        <w:p><w:r><w:rPr><w:b/></w:rPr><w:t>{MISSING}</w:t></w:r>
          <w:r><w:t xml:space="preserve"> Unit 17</w:t></w:r></w:p>
        <w:p><w:r><w:t>ColumnOneMarker</w:t><w:br w:type="column"/>
          <w:t>ColumnTwoMarker</w:t></w:r></w:p>
        <w:tbl><w:tblPr><w:tblW w:w="0" w:type="auto"/></w:tblPr>
          <w:tblGrid><w:gridCol w:w="2100"/><w:gridCol w:w="2100"/></w:tblGrid>
          <w:tr><w:tc><w:p><w:r><w:t>序号</w:t></w:r></w:p></w:tc>
            <w:tc><w:p><w:r><w:t>状态</w:t></w:r></w:p></w:tc></w:tr>
          <w:tr><w:tc><w:p><w:r><w:t>17</w:t></w:r></w:p></w:tc>
            <w:tc><w:p><w:r><w:t>完整</w:t></w:r></w:p></w:tc></w:tr>
          <w:tr><w:tc><w:tcPr><w:gridSpan w:val="2"/></w:tcPr>
            <w:p><w:r><w:t>MergedCellMarker</w:t></w:r></w:p></w:tc></w:tr>
        </w:tbl>
        <w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:cols w:num="2" w:space="720"/></w:sectPr>
      </w:body></w:document>"""
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for name, xml in {
            "[Content_Types].xml": types,
            "_rels/.rels": root_rels,
            "word/document.xml": document,
            "word/styles.xml": styles,
            "word/_rels/document.xml.rels": style_rels,
        }.items():
            archive.writestr(name, xml.encode("utf-8"))


def pdf_stream(dictionary, content):
    return (
        f"<< {dictionary} /Length {len(content)} >>\nstream\n".encode("ascii")
        + content
        + b"\nendstream"
    )


def write_pdf(path, resources, content, objects):
    page = f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources {resources} /Contents 4 0 R >>"
    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        page.encode("ascii"),
        pdf_stream("", content),
        *objects,
    ]
    pdf = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(len(pdf))
        pdf.extend(f"{index} 0 obj\n".encode("ascii") + obj + b"\nendobj\n")
    xref = len(pdf)
    pdf.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode("ascii"))
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    pdf.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii"))
    path.write_bytes(pdf)


def build_text_pdf(path):
    runs = [
        (48, 735, 20, "Synthetic Motion Log"),
        (48, 700, 13, "Integrity PDF marker"),
        (48, 670, 11, "LeftColumnOne"),
        (330, 670, 11, "RightColumnOne"),
        (48, 650, 11, "LeftColumnTwo"),
        (330, 650, 11, "RightColumnTwo"),
        (55, 600, 11, "Sequence"),
        (190, 600, 11, "Status"),
        (55, 570, 11, "17"),
        (190, 570, 11, "Complete"),
        (55, 540, 11, "18"),
        (190, 540, 11, "Missing"),
    ]
    content = "0.8 w 48 530 285 90 re S\n"
    content += "175 530 m 175 620 l S 48 590 m 333 590 l S 48 560 m 333 560 l S\n"
    content += "".join(f"BT /F1 {size} Tf 1 0 0 1 {x} {y} Tm ({text}) Tj ET\n" for x, y, size, text in runs)
    write_pdf(
        path,
        "<< /Font << /F1 5 0 R >> >>",
        content.encode("ascii"),
        [b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>"],
    )


def build_scanned_pdf(path):
    image = Image.new("RGB", (1000, 360), "white")
    draw = ImageDraw.Draw(image)
    draw.text((55, 92), SCAN_TEXT, fill="black", font=ImageFont.load_default(size=48))
    with io.BytesIO() as output:
        image.save(output, format="JPEG", quality=95)
        jpeg = output.getvalue()
    dictionary = (
        "/Type /XObject /Subtype /Image /Width 1000 /Height 360 "
        "/ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode"
    )
    write_pdf(
        path,
        "<< /XObject << /Im1 5 0 R >> >>",
        b"q 500 0 0 180 54 500 cm /Im1 Do Q",
        [pdf_stream(dictionary, jpeg)],
    )


def build_slides(path):
    deck = Presentation()
    slide = deck.slides.add_slide(deck.slide_layouts[5])
    slide.shapes.title.text = TITLE
    slide.shapes.add_textbox(Inches(1), Inches(1.75), Inches(5), Inches(0.6)).text = MISSING
    table = slide.shapes.add_table(2, 2, Inches(1), Inches(2.5), Inches(3), Inches(1)).table
    for row, values in enumerate([("序号", "状态"), ("17", "完整")]):
        for column, value in enumerate(values):
            table.cell(row, column).text = value
    data = CategoryChartData()
    data.categories = ["PptxChartCategoryA", "PptxChartCategoryB"]
    data.add_series("PptxChartSeries", (2, 5))
    chart = slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(5), Inches(2.2), Inches(4), Inches(3), data
    ).chart
    chart.has_title = True
    chart.chart_title.text_frame.text = "PptxChartTitle"
    deck.save(path)


def build_sheet(path):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "实验数据"
    for row in [
        ("序号", "状态", "含缓存公式", "无缓存公式"),
        (17, "完整", "=SUM(1,2)", "=5+6"),
        (18, MISSING, None, None),
    ]:
        sheet.append(row)
    chart = BarChart()
    chart.title = "XlsxChartTitle"
    chart.add_data(Reference(sheet, min_col=1, min_row=2, max_row=3))
    sheet.add_chart(chart, "F3")
    workbook.create_sheet("说明").append((TITLE,))
    with io.BytesIO() as data:
        workbook.save(data)
        with ZipFile(data) as source, ZipFile(path, "w", ZIP_DEFLATED) as target:
            for member in source.infolist():
                content = source.read(member)
                if member.filename == "xl/worksheets/sheet1.xml":
                    root = ET.fromstring(content)
                    root.find(".//m:c[@r='C2']/m:v", NAMESPACES).text = "3"
                    content = ET.tostring(root, encoding="utf-8")
                target.writestr(member, content)


def hash_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_versions(artifacts, wheelhouse):
    versions = {dist.metadata["Name"]: dist.version for dist in importlib.metadata.distributions()}
    write_json(artifacts / "versions.json", {"python": sys.version, "packages": dict(sorted(versions.items()))})
    if wheelhouse is not None:
        from pip._vendor.packaging.utils import parse_wheel_filename

        wheels = []
        for wheel in sorted(wheelhouse.glob("*.whl")):
            name, version, _, _ = parse_wheel_filename(wheel.name)
            extras = "[docx,pdf,pptx,xlsx]" if name == "markitdown" else ""
            wheels.append(f"{name}{extras}=={version} --hash=sha256:{hash_file(wheel)}")
        if not wheels:
            raise ValueError(f"No wheels in {wheelhouse}")
        lock = "# Windows x64 / Python 3.14.0 wheel set tested for V1.0.\n"
        (artifacts / "requirements-lock.txt").write_text(lock + "\n".join(wheels) + "\n", encoding="utf-8")


def run_cli(artifacts, fixture, output, checks):
    command = [sys.executable, "-m", "markitdown", str(fixture), "-o", str(output)]
    process = subprocess.run(command, capture_output=True, timeout=90, cwd=artifacts)
    log_path = artifacts / "conversion-logs" / (fixture.stem + ".log")
    log_path.write_text(
        f"command: {subprocess.list2cmdline(command)}\n"
        f"exit_code: {process.returncode}\nstdout:\n"
        + process.stdout.decode("utf-8", errors="replace")
        + "\nstderr:\n"
        + process.stderr.decode("utf-8", errors="replace"),
        encoding="utf-8",
    )
    text = output.read_bytes().decode("utf-8", errors="strict") if output.exists() else None
    rules = {token: text is not None and token in text for token in checks["present"]}
    rules.update({f"absent {token}": text is not None and token not in text for token in checks["absent"]})
    passed = process.returncode == 0 and text is not None and all(rules.values())
    return {"command": command, "exit_code": process.returncode, "utf8": text is not None, "checks": rules, "pass": passed}


def verify_fixture_structure(fixtures):
    import pdfplumber

    with pdfplumber.open(fixtures / "scan.pdf") as scan:
        page = scan.pages[0]
        scan_check = {"pages": len(scan.pages), "images": len(page.images), "text_glyphs": len(page.chars)}
    workbook = load_workbook(fixtures / "table.xlsx", read_only=True)
    try:
        values = [workbook.active[cell].value for cell in ("C2", "D2")]
    finally:
        workbook.close()
    cached_workbook = load_workbook(fixtures / "table.xlsx", read_only=True, data_only=True)
    try:
        cached_values = [cached_workbook.active[cell].value for cell in ("C2", "D2")]
    finally:
        cached_workbook.close()
    return {
        "scan-image-only-source": {
            "command": "pdfplumber.open(scan.pdf) page.images and page.chars",
            "observed": scan_check,
            "pass": scan_check == {"pages": 1, "images": 1, "text_glyphs": 0},
        },
        "xlsx-formula-caches-source": {
            "command": "openpyxl.load_workbook(table.xlsx, data_only=False/True) cells C2,D2",
            "formula_values": values,
            "cached_values": cached_values,
            "pass": values == ["=SUM(1,2)", "=5+6"] and cached_values == [3, None],
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, required=True)
    parser.add_argument("--wheelhouse", type=Path)
    args = parser.parse_args()
    artifacts = args.artifacts.resolve()
    fixtures = artifacts / "fixtures"
    results = artifacts / "converted"
    for directory in (fixtures, results, artifacts / "conversion-logs"):
        directory.mkdir(parents=True, exist_ok=True)
    build_word(fixtures / "word.docx")
    build_text_pdf(fixtures / "text.pdf")
    build_scanned_pdf(fixtures / "scan.pdf")
    build_slides(fixtures / "slides.pptx")
    build_sheet(fixtures / "table.xlsx")
    (fixtures / "data.csv").write_text("序号,状态\n17,完整\n18,缺失检测\n", encoding="utf-8")
    rules = {
        "word.docx": {"present": [f"# {TITLE}", f"**{MISSING}**", "| 序号 | 状态 |", "| 17 | 完整 |", "ColumnOneMarker", "ColumnTwoMarker", "MergedCellMarker"], "absent": []},
        "text.pdf": {"present": ["Synthetic Motion Log", "Integrity PDF marker", "Sequence", "Status", "17", "Missing"], "absent": []},
        "slides.pptx": {"present": [TITLE, MISSING, "序号", "完整", "PptxChartTitle", "PptxChartSeries", "PptxChartCategoryA | 2.0", "PptxChartCategoryB | 5.0"], "absent": []},
        "table.xlsx": {"present": ["## 实验数据", "## 说明", "序号", "完整", MISSING, "含缓存公式", "无缓存公式", "| 17 | 完整 | 3.0 | NaN |"], "absent": ["SUM(1,2)", "5+6", "XlsxChartTitle"]},
        "data.csv": {"present": ["| 序号 | 状态 |", "| 17 | 完整 |", "| 18 | 缺失检测 |"], "absent": []},
        "scan.pdf": {"present": [], "absent": [SCAN_TEXT]},
    }
    records = verify_fixture_structure(fixtures)
    records.update({
        name: run_cli(artifacts, fixtures / name, results / f"{Path(name).stem}.md", expectation)
        for name, expectation in rules.items()
    })
    from markitdown import MarkItDown

    api = MarkItDown(enable_plugins=False)
    api_text = api.convert_local(str(fixtures / "word.docx")).markdown
    (results / "word-api-local.md").write_text(api_text, encoding="utf-8")
    records["api-local-docx"] = {"command": "MarkItDown(enable_plugins=False).convert_local(word.docx)",
                                 "pass": TITLE in api_text and MISSING in api_text}
    observations = {}
    for stem, markers in {
        "word": ["<td", "colspan", "ColumnOneMarkerColumnTwoMarker", "**"],
        "text": ["|", "LeftColumnOne", "RightColumnOne", "LeftColumnTwo", "RightColumnTwo"],
        "slides": ["PptxChartTitle", "PptxChartCategoryA", "PptxChartSeries", "5.0 || 序号"],
        "table": ["XlsxChartTitle", "SUM(1,2)", "5+6", "|"],
        "scan": [SCAN_TEXT],
    }.items():
        file = results / f"{stem}.md"
        content = file.read_text(encoding="utf-8") if file.exists() else ""
        observations[stem] = {"bytes": file.stat().st_size if file.exists() else None,
                              "markers_present": {token: token in content for token in markers}}
    write_json(artifacts / "acceptance.json", {"tests": records, "observations": observations})
    write_versions(artifacts, args.wheelhouse)
    files = sorted([*fixtures.iterdir(), *results.iterdir()])
    (artifacts / "fixture-output-sha256.txt").write_text(
        "".join(f"{hash_file(path)}  {path.relative_to(artifacts).as_posix()}\n" for path in files),
        encoding="utf-8",
    )
    for name, record in records.items():
        print(f"{name}: {'PASS' if record['pass'] else 'FAIL'}")
    return 0 if all(record["pass"] for record in records.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
