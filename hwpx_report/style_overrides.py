from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, Optional, Set
from lxml import etree

from .style_schema import StyleOptions, ParagraphStyle, CharStyle

NS = {
    'hh': 'http://www.hancom.co.kr/hwpml/2011/head',
    'hp': 'http://www.hancom.co.kr/hwpml/2011/paragraph',
    'hc': 'http://www.hancom.co.kr/hwpml/2011/core',
}


def _ensure_child(parent, tag: str):
    child = parent.find(tag, namespaces=NS)
    if child is None:
        child = etree.SubElement(parent, tag)
    return child


def _set_margin_value(margin_elem, key: str, value: Optional[int]):
    if value is None:
        return
    child = margin_elem.find(f"hc:{key}", namespaces=NS)
    if child is None:
        child = etree.SubElement(margin_elem, f"{{{NS['hc']}}}{key}")
        child.set('unit', 'HWPUNIT')
    child.set('value', str(value))


def _apply_paragraph_style(para_pr, style: ParagraphStyle):
    # align
    if style.align_horizontal or style.align_vertical:
        align = para_pr.find("hh:align", namespaces=NS)
        if align is None:
            align = etree.SubElement(para_pr, f"{{{NS['hh']}}}align")
        if style.align_horizontal:
            align.set('horizontal', style.align_horizontal)
        if style.align_vertical:
            align.set('vertical', style.align_vertical)

    # autoSpacing
    if style.auto_spacing_easian_eng is not None or style.auto_spacing_easian_num is not None:
        auto = para_pr.find("hh:autoSpacing", namespaces=NS)
        if auto is None:
            auto = etree.SubElement(para_pr, f"{{{NS['hh']}}}autoSpacing")
        if style.auto_spacing_easian_eng is not None:
            auto.set('eAsianEng', str(style.auto_spacing_easian_eng))
        if style.auto_spacing_easian_num is not None:
            auto.set('eAsianNum', str(style.auto_spacing_easian_num))

    # breakSetting
    if any(v is not None for v in [
        style.line_wrap, style.keep_with_next, style.keep_lines,
        style.page_break_before, style.widow_orphan
    ]):
        br = para_pr.find("hh:breakSetting", namespaces=NS)
        if br is None:
            br = etree.SubElement(para_pr, f"{{{NS['hh']}}}breakSetting")
        if style.line_wrap:
            br.set('lineWrap', style.line_wrap)
        if style.keep_with_next is not None:
            br.set('keepWithNext', str(style.keep_with_next))
        if style.keep_lines is not None:
            br.set('keepLines', str(style.keep_lines))
        if style.page_break_before is not None:
            br.set('pageBreakBefore', str(style.page_break_before))
        if style.widow_orphan is not None:
            br.set('widowOrphan', str(style.widow_orphan))

    # border
    if any(v is not None for v in [
        style.border_fill_id,
        style.border_offset_left, style.border_offset_right,
        style.border_offset_top, style.border_offset_bottom
    ]):
        border = para_pr.find("hh:border", namespaces=NS)
        if border is None:
            border = etree.SubElement(para_pr, f"{{{NS['hh']}}}border")
        if style.border_fill_id is not None:
            border.set('borderFillIDRef', str(style.border_fill_id))
        if style.border_offset_left is not None:
            border.set('offsetLeft', str(style.border_offset_left))
        if style.border_offset_right is not None:
            border.set('offsetRight', str(style.border_offset_right))
        if style.border_offset_top is not None:
            border.set('offsetTop', str(style.border_offset_top))
        if style.border_offset_bottom is not None:
            border.set('offsetBottom', str(style.border_offset_bottom))

    # margin + lineSpacing inside switch/case/default
    if any(v is not None for v in [
        style.margin_intent, style.margin_left, style.margin_right,
        style.margin_prev, style.margin_next, style.line_spacing_percent
    ]):
        for node in para_pr.xpath(".//hp:switch/hp:case/hh:margin | .//hp:switch/hp:default/hh:margin", namespaces=NS):
            _set_margin_value(node, 'intent', style.margin_intent)
            _set_margin_value(node, 'left', style.margin_left)
            _set_margin_value(node, 'right', style.margin_right)
            _set_margin_value(node, 'prev', style.margin_prev)
            _set_margin_value(node, 'next', style.margin_next)
        if style.line_spacing_percent is not None:
            for node in para_pr.xpath(".//hp:switch/hp:case/hh:lineSpacing | .//hp:switch/hp:default/hh:lineSpacing", namespaces=NS):
                node.set('type', 'PERCENT')
                node.set('value', str(style.line_spacing_percent))
                node.set('unit', 'HWPUNIT')


def _apply_char_style(char_pr, style: CharStyle):
    # basic attrs
    if style.height is not None:
        char_pr.set('height', str(style.height))
    if style.text_color is not None:
        char_pr.set('textColor', style.text_color)
    if style.shade_color is not None:
        char_pr.set('shadeColor', style.shade_color)
    if style.use_kerning is not None:
        char_pr.set('useKerning', str(style.use_kerning))
    if style.use_font_space is not None:
        char_pr.set('useFontSpace', str(style.use_font_space))

    # fontRef
    if style.font_id is not None:
        fr = char_pr.find("hh:fontRef", namespaces=NS)
        if fr is None:
            fr = etree.SubElement(char_pr, f"{{{NS['hh']}}}fontRef")
        for key in ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user']:
            fr.set(key, str(style.font_id))

    # spacing / ratio / relSz / offset
    if style.spacing is not None:
        sp = char_pr.find("hh:spacing", namespaces=NS)
        if sp is None:
            sp = etree.SubElement(char_pr, f"{{{NS['hh']}}}spacing")
        for key in ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user']:
            sp.set(key, str(style.spacing))

    if style.ratio is not None:
        rt = char_pr.find("hh:ratio", namespaces=NS)
        if rt is None:
            rt = etree.SubElement(char_pr, f"{{{NS['hh']}}}ratio")
        for key in ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user']:
            rt.set(key, str(style.ratio))

    if style.rel_size is not None:
        rs = char_pr.find("hh:relSz", namespaces=NS)
        if rs is None:
            rs = etree.SubElement(char_pr, f"{{{NS['hh']}}}relSz")
        for key in ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user']:
            rs.set(key, str(style.rel_size))

    if style.offset is not None:
        of = char_pr.find("hh:offset", namespaces=NS)
        if of is None:
            of = etree.SubElement(char_pr, f"{{{NS['hh']}}}offset")
        for key in ['hangul', 'latin', 'hanja', 'japanese', 'other', 'symbol', 'user']:
            of.set(key, str(style.offset))

    # bold
    if style.bold is not None:
        bold = char_pr.find("hh:bold", namespaces=NS)
        if style.bold:
            if bold is None:
                etree.SubElement(char_pr, f"{{{NS['hh']}}}bold")
        else:
            if bold is not None:
                bold.getparent().remove(bold)

    # underline
    if any(v is not None for v in [style.underline_type, style.underline_shape, style.underline_color]):
        ul = char_pr.find("hh:underline", namespaces=NS)
        if ul is None:
            ul = etree.SubElement(char_pr, f"{{{NS['hh']}}}underline")
        if style.underline_type is not None:
            ul.set('type', style.underline_type)
        if style.underline_shape is not None:
            ul.set('shape', style.underline_shape)
        if style.underline_color is not None:
            ul.set('color', style.underline_color)

    # strikeout
    if any(v is not None for v in [style.strikeout_shape, style.strikeout_color]):
        st = char_pr.find("hh:strikeout", namespaces=NS)
        if st is None:
            st = etree.SubElement(char_pr, f"{{{NS['hh']}}}strikeout")
        if style.strikeout_shape is not None:
            st.set('shape', style.strikeout_shape)
        if style.strikeout_color is not None:
            st.set('color', style.strikeout_color)

    # outline
    if style.outline_type is not None:
        ol = char_pr.find("hh:outline", namespaces=NS)
        if ol is None:
            ol = etree.SubElement(char_pr, f"{{{NS['hh']}}}outline")
        ol.set('type', style.outline_type)

    # shadow
    if any(v is not None for v in [style.shadow_type, style.shadow_color, style.shadow_offset_x, style.shadow_offset_y]):
        sh = char_pr.find("hh:shadow", namespaces=NS)
        if sh is None:
            sh = etree.SubElement(char_pr, f"{{{NS['hh']}}}shadow")
        if style.shadow_type is not None:
            sh.set('type', style.shadow_type)
        if style.shadow_color is not None:
            sh.set('color', style.shadow_color)
        if style.shadow_offset_x is not None:
            sh.set('offsetX', str(style.shadow_offset_x))
        if style.shadow_offset_y is not None:
            sh.set('offsetY', str(style.shadow_offset_y))


def _style_name_map(root) -> Dict[str, Dict[str, str]]:
    result: Dict[str, Dict[str, str]] = {}
    for st in root.xpath(".//hh:style", namespaces=NS):
        name = st.get('name')
        if not name:
            continue
        result[name] = {
            'para': st.get('paraPrIDRef'),
            'char': st.get('charPrIDRef'),
        }
    return result


def _collect_para_ids(root, style_names: Iterable[str]) -> Set[str]:
    mapping = _style_name_map(root)
    ids = set()
    for name in style_names:
        if name in mapping and mapping[name].get('para'):
            ids.add(mapping[name]['para'])
    return ids


def _collect_char_ids(root, style_names: Iterable[str]) -> Set[str]:
    mapping = _style_name_map(root)
    ids = set()
    for name in style_names:
        if name in mapping and mapping[name].get('char'):
            ids.add(mapping[name]['char'])
    return ids


def apply_style_overrides(work_dir: Path, style: Optional[StyleOptions]) -> None:
    if style is None:
        return

    header_path = Path(work_dir) / "Contents" / "header.xml"
    if not header_path.exists():
        return

    parser = etree.XMLParser(remove_blank_text=False)
    tree = etree.parse(str(header_path), parser)
    root = tree.getroot()

    # Apply default paragraph/character style to all
    if style.paragraph:
        for pp in root.xpath(".//hh:paraPr", namespaces=NS):
            _apply_paragraph_style(pp, style.paragraph)

    if style.character:
        for cp in root.xpath(".//hh:charPr", namespaces=NS):
            _apply_char_style(cp, style.character)

    # Apply style name based overrides
    if style.style_names:
        p_ids = _collect_para_ids(root, style.style_names)
        c_ids = _collect_char_ids(root, style.style_names)
        if style.paragraph:
            for pp in root.xpath(".//hh:paraPr", namespaces=NS):
                if pp.get('id') in p_ids:
                    _apply_paragraph_style(pp, style.paragraph)
        if style.character:
            for cp in root.xpath(".//hh:charPr", namespaces=NS):
                if cp.get('id') in c_ids:
                    _apply_char_style(cp, style.character)

    if style.paragraph_by_style:
        for name, st in style.paragraph_by_style.items():
            ids = _collect_para_ids(root, [name])
            for pp in root.xpath(".//hh:paraPr", namespaces=NS):
                if pp.get('id') in ids:
                    _apply_paragraph_style(pp, st)

    if style.character_by_style:
        for name, st in style.character_by_style.items():
            ids = _collect_char_ids(root, [name])
            for cp in root.xpath(".//hh:charPr", namespaces=NS):
                if cp.get('id') in ids:
                    _apply_char_style(cp, st)

    # Apply id specific overrides
    if style.paragraph_by_id:
        for pid, st in style.paragraph_by_id.items():
            for pp in root.xpath(f".//hh:paraPr[@id='{pid}']", namespaces=NS):
                _apply_paragraph_style(pp, st)

    if style.character_by_id:
        for cid, st in style.character_by_id.items():
            for cp in root.xpath(f".//hh:charPr[@id='{cid}']", namespaces=NS):
                _apply_char_style(cp, st)

    tree.write(str(header_path), encoding="utf-8", xml_declaration=True, pretty_print=False)
