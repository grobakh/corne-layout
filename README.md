# W-Corne keymap

A four-layer [Vial](https://vial.rocks/) keymap for the 46-key W-Corne split keyboard (Kailh Choc low-profile silent switches), built around the **[Iris](https://grobakh.github.io/iris/)** alpha layout.

**Site:** https://grobakh.github.io/corne-layout/ · [Русская версия](https://grobakh.github.io/corne-layout/ru/)

![All layers](assets/overview.svg)

White: Iris base. Blue, top left: symbols, digits and navigation (hold `⌫` or `⌦`). Orange, top right: media, mouse and system (hold `⏎`). Grey, bottom left: QWERTY for Russian and gaming.

## Principles

- No home-row mods. `⌃` and `⇧` live on the left outer column, `⌘` on the left outer thumb, `⌥` is the hold of `⎋` on the right outer thumb.
- `⌫` and `⌦` both hold the symbol layer, one per thumb.
- A plain Shift on the bottom outer key of each half; both at once are Caps Lock.
- Modifiers and thumbs stay in place on every layer.

## Layer 0: Iris

![Iris](assets/layer-base.svg)

| Position | Tap | Hold |
| --- | --- | --- |
| Left outer column | `⇥` `⌃` `⇧` | |
| Right outer column | `[` `]` `⇧` | |
| Left thumbs, outer → inner | `⌘` `⌫` `␣` | `⌫` → symbols |
| Right thumbs, inner → outer | `⏎` `⌦` `⎋` | `⏎` → system, `⌦` → symbols, `⎋` → `⌥` |

The alphas are [Iris](https://grobakh.github.io/iris/): `srnt` under the left hand, `caei` under the right, `ou` above `ae`, `z x , . /` in their usual places.

## Layer 1: QWERTY · Russian · gaming

![QWERTY](assets/layer-qwerty.svg)

The same frame with QWERTY letters; `'` moves to the right outer column. A default layer, set and cleared from the system layer. Used for games and for Russian ЙЦУКЕН, where the right-edge keys `[ ; ' , .` type х ж э б ю; Russian takes its comma and period from layer 5.

## Layer 5: symbols, digits, navigation (hold `⌫` or `⌦`)

![Symbols and navigation](assets/layer-sym-nav.svg)

- Left: `1–5`; inverted-T arrows with `Home`/`End` beside `↑` and `PgUp`/`PgDn` on the inner column; `⌘` and `⌥` on the pinky column next to the arrows; `⎋` top outer.
- Right: `6–0`; `- ( ) [ ]` on the home row; `= * ^ & ;` on the bottom row; `` ` `` `\` on the outer column.
  - `^` `&` under the comma and period are Shift + `6` `7`: the macOS Russian layout turns them into `,` `.`.
  - `*` is the numpad asterisk, the same in English and Russian, next to `=` / `+`.
  - `;` has no key on the Iris base and takes the key under `/ ?`.
- Key overrides on this layer: Shift + `(` `)` → `<` `>`; Shift + `[` `]` → `[` `]`. Shift + `=` → `=` and Shift + `\` → `\` are present but disabled.

## Layer 6: media, mouse, system (hold `⏎`)

![Media, mouse and system](assets/layer-media-mouse.svg)

- Left top row: `⏯`, Iris as default layer, `⌃⌥⌘1` (ABC), QWERTY as default layer, `⌃⌥⌘2` (Russian), `⌃⌥⌘3` (Greek).
- Left: mouse inverted T, horizontal wheel beside `M↑`, vertical wheel on the inner column; thumbs: `⌃⌥⌘`, right click, left click.
- Right: `F9–F12` / `F5–F8` / `F1–F4`; `Mute`, `Vol−`, `Vol+` on the inner column; `⌃⌥⌘[` / `⌃⌥⌘]` (previous / next app) on the outer column.

## Combos

| Keys | Result |
| --- | --- |
| `⇧` + `⇧` | Caps Lock |
| `⌃` + `␣` | `⏎` |
| `⌃` + `⌘` | `⌘V` |

## macOS

`⌃⌥⌘` is a [Hammerspoon](https://www.hammerspoon.org/) lead: `1` `2` `3` switch input source (ABC, Russian, Greek), `[` `]` cycle apps, `,` `.` move a window between displays, `/` opens a window switcher, letters launch apps.

## Settings

Tapping term 165 ms, permissive hold on, combo term 50 ms, Auto Shift off.

## Files

- `vial/corne.vil`: the keymap. Load it in Vial with *File → Load saved layout*.
- `tools/render_keymap.py`: renders every picture in `assets/` from the `.vil` (`python3 tools/render_keymap.py`).
- `index.html`, `ru/index.html`: the GitHub Pages site.
