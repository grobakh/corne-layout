import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VIL = ROOT / "vial" / "corne.vil"
OUT = ROOT / "assets"

U = 64
KEY = 58
PAD = 24
STAGGER = [0.38, 0.38, 0.12, 0.0, 0.14, 0.23]
INNER = [(6.0, 0.6), (6.0, 1.6)]
THUMBS = [(3.55, 3.25, 0, 1.0), (4.62, 3.38, 12, 1.0), (5.72, 3.6, 28, 1.45)]
GAP = 2.4

INK = "#e8eaf0"
MUTED = "#8b93a3"
FAINT = "#4a5160"
KEYFILL = "#1b1f27"
KEYSTROKE = "#2b313d"
BG = "#11141a"
HELDFILL = "#2a2134"
HELDSTROKE = "#4a3a63"
HELDINK = "#b9a6ff"
LAYER_INK = {"base": INK, "qwerty": "#a7afbd", "l5": "#6cb6ff", "l6": "#ffaa5a"}

NAMED = {
    "TAB": "⇥", "LCTRL": "⌃", "RCTRL": "⌃", "LSHIFT": "⇧", "RSHIFT": "⇧", "LGUI": "⌘", "RGUI": "⌘",
    "LALT": "⌥", "RALT": "⌥", "SPACE": "␣", "ENTER": "⏎", "BSPACE": "⌫", "DELETE": "⌦", "ESCAPE": "⎋",
    "QUOTE": "'", "COMMA": ",", "DOT": ".", "SLASH": "/", "SCOLON": ";", "LBRACKET": "[", "RBRACKET": "]",
    "MINUS": "-", "EQUAL": "=", "GRAVE": "`", "BSLASH": "\\", "KP_ASTERISK": "*",
    "HOME": "Home", "END": "End", "PGUP": "PgUp", "PGDOWN": "PgDn",
    "UP": "↑", "DOWN": "↓", "LEFT": "←", "RIGHT": "→",
    "MS_U": "M↑", "MS_D": "M↓", "MS_L": "M←", "MS_R": "M→",
    "WH_U": "W↑", "WH_D": "W↓", "WH_L": "W←", "WH_R": "W→",
    "BTN1": "Click", "BTN2": "R·Click", "MPLY": "⏯", "MUTE": "Mute", "VOLU": "Vol+", "VOLD": "Vol−",
    "CAPSLOCK": "Caps",
}
SHIFTED = {
    "QUOTE": '"', "COMMA": "<", "DOT": ">", "SLASH": "?", "SCOLON": ":", "LBRACKET": "{", "RBRACKET": "}",
    "MINUS": "_", "EQUAL": "+", "GRAVE": "~", "BSLASH": "|",
    "1": "!", "2": "@", "3": "#", "4": "$", "5": "%", "6": "^", "7": "&", "8": "*", "9": "(", "0": ")",
}
SHIFTED_DIGIT = {"9": "(", "0": ")", "6": "^", "7": "&", "1": "!", "2": "@", "3": "#", "4": "$", "5": "%", "8": "*"}
MOD_GLYPHS = [("CTL", "⌃"), ("ALT", "⌥"), ("SFT", "⇧"), ("GUI", "⌘")]
LAYER_NAMES = {0: "Iris", 1: "QWERTY", 5: "L5", 6: "L6"}
INPUT_SOURCES = {"1": "ABC", "2": "RU", "3": "ΕΛ", "LBRACKET": "App←", "RBRACKET": "App→"}


def basic(code):
    name = code[3:] if code.startswith("KC_") else code
    if name in NAMED:
        return NAMED[name], SHIFTED.get(name)
    if re.fullmatch(r"F\d+", name):
        return name, None
    if len(name) == 1:
        return name.lower() if name.isalpha() else name, SHIFTED.get(name)
    return name, SHIFTED.get(name)


def legend(code, overrides=None):
    if code in (-1, "KC_NO", "KC_TRNS"):
        return None
    if m := re.fullmatch(r"LT(\d)\((\w+)\)", code):
        tap, _ = basic(m.group(2))
        return {"main": tap, "hold": LAYER_NAMES.get(int(m.group(1)), "L" + m.group(1))}
    if m := re.fullmatch(r"(\w)ALT_T\((\w+)\)", code):
        tap, _ = basic(m.group(2))
        return {"main": tap, "hold": "⌥"}
    if m := re.fullmatch(r"OSM\((.+)\)", code):
        mods = m.group(1)
        return {"main": "".join(glyph for name, glyph in MOD_GLYPHS if name in mods)}
    if m := re.fullmatch(r"DF\((\d)\)", code):
        return {"main": LAYER_NAMES.get(int(m.group(1)), m.group(1)), "hold": "base"}
    if m := re.fullmatch(r"LCAG\((\w+)\)", code):
        arg = m.group(1).replace("KC_", "")
        return {"main": INPUT_SOURCES.get(arg, arg), "hold": "⌃⌥⌘"}
    if m := re.fullmatch(r"LSFT\(KC_(\w+)\)", code):
        shifted = SHIFTED_DIGIT.get(m.group(1)) or SHIFTED.get(m.group(1), "⇧" + m.group(1))
        over = (overrides or {}).get(code)
        return {"main": shifted, "shift": over}
    if m := re.fullmatch(r"LGUI\((\w+)\)", code):
        tap, _ = basic(m.group(1))
        return {"main": "⌘" + tap.upper()}
    main, shift = basic(code)
    over = (overrides or {}).get(code)
    return {"main": main, "shift": (over or None) if over is not None else shift}


def positions():
    keys = {}
    for side in ("L", "R"):
        for row in range(3):
            for col in range(6):
                keys[(side, "a", row, col)] = (col, row + STAGGER[col], 0, 1.0)
        for i, (x, y) in enumerate(INNER):
            keys[(side, "i", i, 0)] = (x, y, 0, 1.0)
        for i, (x, y, rot, h) in enumerate(THUMBS):
            keys[(side, "t", i, 0)] = (x, y, rot, h)
    return keys


def to_px(side, x, y, rot):
    half = 6.0 + GAP / 2
    if side == "L":
        return PAD + x * U + KEY / 2, PAD + y * U + KEY / 2, rot
    mx = 2 * half - x
    return PAD + mx * U + KEY / 2, PAD + y * U + KEY / 2, -rot


def matrix_slot(layer, side, kind, row, col):
    if kind == "a":
        if side == "L":
            return layer[row][col]
        if col == 0:
            return layer[3][9 + row]
        return layer[row][12 - col]
    if kind == "i":
        if side == "L":
            return layer[3][row]
        return layer[row][6]
    if side == "L":
        return layer[3][3 + row]
    return layer[3][8 - row]


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def text(x, y, s, size, fill, weight=500, anchor="middle"):
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
        f'text-anchor="{anchor}" dominant-baseline="central">{esc(s)}</text>'
    )


def fit(s, base):
    n = len(s)
    if n <= 1:
        return base
    if n == 2:
        return base * 0.82
    if n <= 4:
        return base * 0.62
    return base * 0.5


def key_shape(cx, cy, rot, h, fill, stroke, accent=None, dashed=False):
    w, hh = KEY, KEY * h
    dash = ' stroke-dasharray="4 4"' if dashed else ""
    parts = [
        f'<g transform="translate({cx:.1f} {cy:.1f}) rotate({rot})">',
        f'<rect x="{-w/2:.1f}" y="{-hh/2:.1f}" width="{w}" height="{hh:.1f}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{dash}/>',
    ]
    if accent:
        parts.append(f'<rect x="{-w/2+8:.1f}" y="{-hh/2+4:.1f}" width="{w-16}" height="3" rx="1.5" fill="{accent}" opacity="0.9"/>')
    return parts


def unused(layout, slot):
    return all(matrix_slot(layer, *slot) in (-1, "KC_NO") for layer in layout)


def holds_layer(layout, slot, layer_index):
    code = matrix_slot(layout[0], *slot)
    return isinstance(code, str) and code.startswith(f"LT{layer_index}(")


def render_layer(layout, layer_index, ink, overrides):
    layer = layout[layer_index]
    body = []
    for slot, (x, y, rot, h) in positions().items():
        side, kind, row, col = slot
        cx, cy, r = to_px(side, x, y, rot)
        code = matrix_slot(layer, *slot)
        lg = legend(code, overrides)
        held = layer_index > 1 and holds_layer(layout, slot, layer_index)
        if unused(layout, slot):
            body += key_shape(cx, cy, r, h, "none", KEYSTROKE, dashed=True)
        else:
            body += key_shape(cx, cy, r, h, HELDFILL if held else KEYFILL, HELDSTROKE if held else KEYSTROKE)
        if held and not lg:
            body.append(text(0, 1, "held", 11, HELDINK, 600))
        elif lg:
            main = lg["main"]
            body.append(text(0, 2 if lg.get("hold") or held else 1, main, round(fit(main, 22)), ink, 600))
            if lg.get("shift"):
                body.append(text(-KEY / 2 + 10, -KEY / 2 + 12, lg["shift"], 12, MUTED, 500, "start"))
            if held:
                body.append(text(0, KEY * h / 2 - 11, "held", 10, HELDINK, 600))
            elif lg.get("hold"):
                body.append(text(0, KEY * h / 2 - 11, lg["hold"], 10, MUTED, 600))
        body.append("</g>")
    return wrap(body)


def render_overview(layout, overrides):
    body = []
    for (side, kind, row, col), (x, y, rot, h) in positions().items():
        cx, cy, r = to_px(side, x, y, rot)
        base = legend(matrix_slot(layout[0], side, kind, row, col))
        l5 = legend(matrix_slot(layout[5], side, kind, row, col), overrides)
        l6code = matrix_slot(layout[6], side, kind, row, col)
        l6 = legend(l6code)
        qw = legend(matrix_slot(layout[1], side, kind, row, col))
        if unused(layout, (side, kind, row, col)):
            body += key_shape(cx, cy, r, h, "none", KEYSTROKE, dashed=True)
        else:
            body += key_shape(cx, cy, r, h, KEYFILL, KEYSTROKE)
        if base:
            main = base["main"]
            body.append(text(0, 3, main, round(fit(main, 21)), INK, 650))
            if base.get("hold"):
                body.append(text(0, KEY * h / 2 - 10, base["hold"], 9, MUTED, 600))
        if l5 and l5["main"] != (base or {}).get("main"):
            s = l5["main"]
            body.append(text(-KEY / 2 + 6, -KEY * h / 2 + 10, s, 10 if len(s) < 4 else 8.5, LAYER_INK["l5"], 600, "start"))
        if l6 and l6code != "KC_TRNS" and l6["main"] != (base or {}).get("main"):
            s = l6["main"]
            body.append(text(KEY / 2 - 6, -KEY * h / 2 + 10, s, 10 if len(s) < 4 else 8.5, LAYER_INK["l6"], 600, "end"))
        if qw and kind == "a" and qw["main"] != (base or {}).get("main"):
            body.append(text(-KEY / 2 + 6, KEY * h / 2 - 9, qw["main"], 9, "#6f7889", 500, "start"))
        body.append("</g>")
    return wrap(body)


def wrap(body):
    width = PAD * 2 + (12.0 + GAP) * U + KEY - U + U
    height = PAD * 2 + 4.35 * U + KEY * 0.45
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" '
        f'font-family="JetBrains Mono, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace">'
        f'<rect width="100%" height="100%" rx="18" fill="{BG}"/>'
    )
    return head + "".join(body) + "</svg>\n"


def shift_legends(vil, layer):
    present = {code for row in layer for code in row}
    out = {}
    for ko in vil.get("key_override", []):
        if ko["trigger"] == "KC_NO" or not ko["options"] & 0x80:
            continue
        trigger, replacement = ko["trigger"], legend(ko["replacement"])["main"]
        if trigger in present:
            out[trigger] = replacement
        elif (m := re.fullmatch(r"LSFT\((KC_\w+)\)", trigger)) and m.group(1) in present:
            out[m.group(1)] = "" if replacement == basic(m.group(1))[0] else replacement
    return out


def main():
    vil = json.loads(VIL.read_text())
    layout = vil["layout"]
    l5_shift = shift_legends(vil, layout[5])
    OUT.mkdir(exist_ok=True)
    files = {
        "layer-base.svg": render_layer(layout, 0, LAYER_INK["base"], {}),
        "layer-qwerty.svg": render_layer(layout, 1, LAYER_INK["qwerty"], {}),
        "layer-sym-nav.svg": render_layer(layout, 5, LAYER_INK["l5"], l5_shift),
        "layer-media-mouse.svg": render_layer(layout, 6, LAYER_INK["l6"], {}),
        "overview.svg": render_overview(layout, l5_shift),
    }
    for name, svg in files.items():
        (OUT / name).write_text(svg)
        print("wrote", OUT / name, file=sys.stderr)


if __name__ == "__main__":
    main()
