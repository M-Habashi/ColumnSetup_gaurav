from __future__ import annotations

import argparse
import copy
import os
import tempfile
import zipfile
from pathlib import Path

from lxml import etree
from PIL import Image


NS = {
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
}
W = f"{{{NS['w']}}}"
R = f"{{{NS['r']}}}"


def add_run(paragraph: etree._Element, text: str, run_properties: etree._Element | None) -> None:
    run = etree.SubElement(paragraph, W + "r")
    if run_properties is not None:
        run.append(copy.deepcopy(run_properties))
    text_node = etree.SubElement(run, W + "t")
    if text.startswith(" ") or text.endswith(" "):
        text_node.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    text_node.text = text


def add_ref_field(paragraph: etree._Element, bookmark: str, display: str,
                  run_properties: etree._Element | None) -> None:
    for field_type in ("begin",):
        run = etree.SubElement(paragraph, W + "r")
        if run_properties is not None:
            run.append(copy.deepcopy(run_properties))
        field = etree.SubElement(run, W + "fldChar")
        field.set(W + "fldCharType", field_type)

    instruction_run = etree.SubElement(paragraph, W + "r")
    if run_properties is not None:
        instruction_run.append(copy.deepcopy(run_properties))
    instruction = etree.SubElement(instruction_run, W + "instrText")
    instruction.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    instruction.text = f" REF {bookmark} \\h \\* MERGEFORMAT "

    separate_run = etree.SubElement(paragraph, W + "r")
    if run_properties is not None:
        separate_run.append(copy.deepcopy(run_properties))
    separate = etree.SubElement(separate_run, W + "fldChar")
    separate.set(W + "fldCharType", "separate")

    display_run = etree.SubElement(paragraph, W + "r")
    if run_properties is not None:
        display_run.append(copy.deepcopy(run_properties))
    display_node = etree.SubElement(display_run, W + "t")
    display_node.text = display

    end_run = etree.SubElement(paragraph, W + "r")
    if run_properties is not None:
        end_run.append(copy.deepcopy(run_properties))
    end = etree.SubElement(end_run, W + "fldChar")
    end.set(W + "fldCharType", "end")


def patch_document(document_xml: bytes, relationship_id: str,
                   image_size: tuple[int, int]) -> bytes:
    root = etree.fromstring(document_xml)

    image_paragraphs = root.xpath(
        f".//w:p[.//a:blip[@r:embed='{relationship_id}']]", namespaces=NS
    )
    if len(image_paragraphs) != 1:
        raise RuntimeError(f"Expected one Figure 14 image paragraph; found {len(image_paragraphs)}")
    image_paragraph = image_paragraphs[0]
    extents = image_paragraph.xpath(".//wp:extent | .//a:xfrm/a:ext", namespaces=NS)
    if not extents:
        raise RuntimeError("Figure 14 image has no editable extent")
    width_emu = int(extents[0].get("cx"))
    height_emu = round(width_emu * image_size[1] / image_size[0])
    for extent in extents:
        extent.set("cx", str(width_emu))
        extent.set("cy", str(height_emu))
    for description in image_paragraph.xpath(".//*[@descr]", namespaces=NS):
        description.set("descr", "fig_case3_hysteresis.png")

    caption_paragraphs = root.xpath(
        ".//w:p[.//w:bookmarkStart[@w:name='fig_14']]", namespaces=NS
    )
    if len(caption_paragraphs) != 1:
        raise RuntimeError(f"Expected one fig_14 caption; found {len(caption_paragraphs)}")
    caption = caption_paragraphs[0]
    caption_text_nodes = caption.xpath(".//w:t", namespaces=NS)
    zoom_nodes = [node for node in caption_text_nodes if node.text and "Zoomed-in" in node.text]
    if zoom_nodes:
        if len(zoom_nodes) != 1:
            raise RuntimeError("Could not uniquely identify the Figure 14 zoom-caption text")
        zoom_index = caption_text_nodes.index(zoom_nodes[0])
        zoom_nodes[0].text = (
            ": Force-displacement hysteresis response of the degrading "
            "Bouc-Wen specimen in Case III."
        )
        for node in caption_text_nodes[zoom_index + 1:]:
            node.text = ""
    elif "Force-displacement hysteresis response" not in "".join(
            node.text or "" for node in caption_text_nodes):
        raise RuntimeError("Figure 14 caption is neither the zoom nor hysteresis caption")

    discussion = root.xpath(
        ".//w:p[contains(string(.), 'Case III') and "
        "contains(string(.), 'controller-switching framework')]", namespaces=NS
    )
    if len(discussion) != 1:
        raise RuntimeError(f"Expected one Case III discussion paragraph; found {len(discussion)}")
    paragraph = discussion[0]
    run_properties = paragraph.xpath("./w:r[last()]/w:rPr", namespaces=NS)
    run_properties = run_properties[0] if run_properties else None
    existing_fig14_ref = paragraph.xpath(
        ".//w:instrText[contains(., 'REF fig_14')]", namespaces=NS
    )
    if not existing_fig14_ref:
        add_run(paragraph, " The corresponding specimen force-displacement hysteresis is shown in Figure ", run_properties)
        add_ref_field(paragraph, "fig_14", "14", run_properties)
        add_run(paragraph, ", illustrating the nonlinear cyclic response retained after controller switching.", run_properties)

    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input_docx", type=Path)
    parser.add_argument("hysteresis_png", type=Path)
    parser.add_argument("output_docx", type=Path)
    args = parser.parse_args()

    with Image.open(args.hysteresis_png) as image:
        image_size = image.size
    image_bytes = args.hysteresis_png.read_bytes()

    with zipfile.ZipFile(args.input_docx) as source:
        relationships = etree.fromstring(source.read("word/_rels/document.xml.rels"))
        relationship = relationships.xpath(
            "./rel:Relationship[@Id='rId136']",
            namespaces={"rel": "http://schemas.openxmlformats.org/package/2006/relationships"},
        )
        if len(relationship) != 1 or relationship[0].get("Target") != "media/image14.png":
            raise RuntimeError("Figure 14 no longer maps from rId136 to media/image14.png")
        patched_xml = patch_document(source.read("word/document.xml"), "rId136", image_size)

        args.output_docx.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(
            prefix=args.output_docx.stem + "_", suffix=".docx",
            dir=args.output_docx.parent, delete=False
        ) as temporary:
            temporary_path = Path(temporary.name)
        try:
            with zipfile.ZipFile(temporary_path, "w") as destination:
                for info in source.infolist():
                    if info.filename == "word/document.xml":
                        data = patched_xml
                    elif info.filename == "word/media/image14.png":
                        data = image_bytes
                    else:
                        data = source.read(info.filename)
                    destination.writestr(info, data)
            os.replace(temporary_path, args.output_docx)
        finally:
            if temporary_path.exists():
                temporary_path.unlink()

    with zipfile.ZipFile(args.output_docx) as result:
        if result.testzip() is not None:
            raise RuntimeError("The revised DOCX ZIP package failed validation")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
