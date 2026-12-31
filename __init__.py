from __future__ import annotations
import re


class TextNormalizer:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING",),
            },
            "optional": {
                # 改行制御
                "newlines_to_space": ("BOOLEAN", {"default": False}),
                "max_consecutive_newlines": ("INT", {"default": 1, "min": 0, "max": 20, "tooltip": "0 = unlimited. Applies when newlines_to_space is off."}),
                "normalize_crlf": ("BOOLEAN", {"default": True}),

                # 余計な文字の圧縮
                "collapse_spaces": ("BOOLEAN", {"default": True}),
                "collapse_commas": ("BOOLEAN", {"default": True}),

                # コメント除外
                "strip_comments": ("BOOLEAN", {"default": True}),

                # 仕上げ
                "strip_ends": ("BOOLEAN", {"default": True}),
            },
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("text",)
    FUNCTION = "run"
    CATEGORY = "strings"


    @staticmethod
    def _find_slash_comment(line):
        start = 0
        while True:
            idx = line.find("//", start)
            if idx == -1:
                return -1
            if idx == 0 or line[idx - 1].isspace() or line[idx - 1] in ",;":
                return idx
            start = idx + 2

    @staticmethod
    def _strip_comments(text):
        """Remove prompt comments before dynamic prompt expansion.

        Supported comment forms:
        - # line comments
        - // line comments
        - C-style block comments: /* ... */

        Escape sequences are supported so the comment markers themselves can be kept:
        - \\#   -> #
        - \\//  -> //
        - \\/*  -> /*
        - \\*/  -> */
        - \\\\   -> \\
        """
        if not text:
            return ""

        ESC_HASH = "\uE000"
        ESC_SLASHSLASH = "\uE001"
        ESC_BLOCK_OPEN = "\uE002"
        ESC_BLOCK_CLOSE = "\uE003"
        ESC_BACKSLASH = "\uE004"

        # Protect escaped markers first so they survive stripping.
        text = text.replace(r"\\", ESC_BACKSLASH)
        text = text.replace(r"\#", ESC_HASH)
        text = text.replace(r"\//", ESC_SLASHSLASH)
        text = text.replace(r"\/*", ESC_BLOCK_OPEN)
        text = text.replace(r"\*/", ESC_BLOCK_CLOSE)

        # Distinguish block-only lines from existing blank lines.
        block = "\uE005"
        while block in text:
            block += "\uE005"
        text = re.sub(r"/\*.*?\*/", block, text, flags=re.DOTALL)

        lines = []
        for raw in text.splitlines(keepends=True):
            line = raw.rstrip("\r\n")
            ending = raw[len(line):]
            if block in line:
                line = line.replace(block, "")
                if not line.strip():
                    continue
            if line.lstrip().startswith("#"):
                continue

            slash_idx = TextNormalizer._find_slash_comment(line)

            if slash_idx != -1:
                line = line[:slash_idx].rstrip()
                if not line:
                    continue

            lines.append(line + ending)

        text = "".join(lines)

        # Restore escaped markers.
        text = text.replace(ESC_HASH, "#")
        text = text.replace(ESC_SLASHSLASH, "//")
        text = text.replace(ESC_BLOCK_OPEN, "/*")
        text = text.replace(ESC_BLOCK_CLOSE, "*/")
        text = text.replace(ESC_BACKSLASH, "\\")

        return text

    def run(
        self,
        text: str,
        newlines_to_space: bool = False,
        max_consecutive_newlines: int = 1,
        normalize_crlf: bool = True,
        collapse_spaces: bool = True,
        collapse_commas: bool = False,
        strip_comments: bool = True,
        strip_ends: bool = True,
    ):
        out = text
        # コメント除外
        if strip_comments:
            out = self._strip_comments(out)

        # 改行正規化
        if normalize_crlf:
            out = out.replace("\r\n", "\n").replace("\r", "\n")

        if newlines_to_space:
            # 改行をすべてスペースへ
            out = re.sub(r"\r\n?|\n", " ", out)
        elif max_consecutive_newlines > 0:
            # 連続改行を圧縮
            def limit_newlines(match):
                return "".join(match.group().splitlines(keepends=True)[:max_consecutive_newlines])

            out = re.sub(r"[\r\n]+", limit_newlines, out)

        # スペース圧縮
        if collapse_spaces:
            out = re.sub(r" {2,}", " ", out)

        # Collapse commas and keep exactly one space after each comma.
        if collapse_commas:
            out = re.sub(r",+[ \t]*", ", ", out)

        if strip_ends:
            out = out.strip()

        return (out,)

NODE_CLASS_MAPPINGS = {
    "TextNormalizer": TextNormalizer,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextNormalizer": "Text Normalizer (CLIP Prep)",
}
