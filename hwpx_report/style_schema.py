from __future__ import annotations

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ParagraphStyle(BaseModel):
    # Paragraph spacing and layout
    line_spacing_percent: Optional[int] = Field(
        None, description="Line spacing percent (e.g., 120, 160)", ge=0, le=300
    )
    margin_intent: Optional[int] = Field(
        None, description="Indent (HWPUNIT)")
    margin_left: Optional[int] = Field(None, description="Left margin (HWPUNIT)")
    margin_right: Optional[int] = Field(None, description="Right margin (HWPUNIT)")
    margin_prev: Optional[int] = Field(None, description="Space before (HWPUNIT)")
    margin_next: Optional[int] = Field(None, description="Space after (HWPUNIT)")

    # Alignment
    align_horizontal: Optional[str] = Field(
        None, description="LEFT/RIGHT/CENTER/JUSTIFY/DISTRIBUTE")
    align_vertical: Optional[str] = Field(
        None, description="BASELINE/TOP/CENTER/BOTTOM")

    # Auto spacing
    auto_spacing_easian_eng: Optional[int] = Field(None, description="0/1")
    auto_spacing_easian_num: Optional[int] = Field(None, description="0/1")

    # Line wrapping / breaking
    line_wrap: Optional[str] = Field(None, description="BREAK/KEEP_WORD")
    keep_with_next: Optional[int] = Field(None, description="0/1")
    keep_lines: Optional[int] = Field(None, description="0/1")
    page_break_before: Optional[int] = Field(None, description="0/1")
    widow_orphan: Optional[int] = Field(None, description="0/1")

    # Border
    border_fill_id: Optional[str] = Field(None, description="borderFillIDRef")
    border_offset_left: Optional[int] = Field(None)
    border_offset_right: Optional[int] = Field(None)
    border_offset_top: Optional[int] = Field(None)
    border_offset_bottom: Optional[int] = Field(None)


class CharStyle(BaseModel):
    # Character basic
    height: Optional[int] = Field(None, description="Font height (HWPUNIT)")
    text_color: Optional[str] = Field(None, description="Hex color like #000000")
    shade_color: Optional[str] = Field(None, description="Hex color like none/#FFFFFF")

    # Kerning/spacing
    spacing: Optional[int] = Field(None, description="Letter spacing (HWPUNIT)")
    ratio: Optional[int] = Field(None, description="Width ratio")
    rel_size: Optional[int] = Field(None, description="Relative size")
    offset: Optional[int] = Field(None, description="Baseline offset (HWPUNIT)")

    # Font
    font_id: Optional[int] = Field(None, description="Font face id (from header.xml)")

    # Decorations
    bold: Optional[bool] = Field(None)
    underline_type: Optional[str] = Field(None)
    underline_shape: Optional[str] = Field(None)
    underline_color: Optional[str] = Field(None)
    strikeout_shape: Optional[str] = Field(None)
    strikeout_color: Optional[str] = Field(None)
    outline_type: Optional[str] = Field(None)
    shadow_type: Optional[str] = Field(None)
    shadow_color: Optional[str] = Field(None)
    shadow_offset_x: Optional[int] = Field(None)
    shadow_offset_y: Optional[int] = Field(None)

    # Flags
    use_kerning: Optional[int] = Field(None, description="0/1")
    use_font_space: Optional[int] = Field(None, description="0/1")


class StyleOptions(BaseModel):
    paragraph: Optional[ParagraphStyle] = None
    character: Optional[CharStyle] = None

    paragraph_by_id: Optional[Dict[str, ParagraphStyle]] = None
    character_by_id: Optional[Dict[str, CharStyle]] = None

    # Apply to named styles in header.xml (hh:style name=...)
    style_names: Optional[List[str]] = None
    paragraph_by_style: Optional[Dict[str, ParagraphStyle]] = None
    character_by_style: Optional[Dict[str, CharStyle]] = None
