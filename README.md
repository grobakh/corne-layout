# Corne Vial Layout

This repository describes my current Corne Vial key layout.

## Repository structure

- `vial/` contains my current Vial configuration (`corne.vil`).
- `assets/` contains layer screenshots and visuals.

## Assets

- [BASE](assets/BASE.png)
- [NAV-EDIT-NUM](assets/NAV-EDIT-NUM.png)
- [SYM-NUM-FN](assets/SYM-NUM-FN.png)
- [MEDIA](assets/MEDIA.png)
- [GAME](assets/GAME.png)
- [GAME-ALT](assets/GAME-ALT.png)

## Layer 0: Base layer

Base layer is focused on alpha input and fast typing.

- Alpha keys are on the main typing area.
- `Tab` is `LCTL_T(KC_TAB)`:
  - tap = `Tab`
  - hold = `Control`
- Left and right `Shift` are regular dedicated keys for fast typing.
- `Space` is on thumb.
- All major mods (`Shift`, `Control`, `GUI`, `Alt`) are available any time on dedicated keys, not home-row mods.
- `Enter` is intentionally moved to other layers and combos.

![Base layer](assets/BASE.png)

## Combos

Important combos from the Vial config:

- `LShift + RShift` -> `Caps Lock`
- `MO(4) + MO(5)` -> `MO(6)` while any of one is held after press
- `MO(4) + Space` -> `Enter`

The `MO(4) + Space` combo is a convenience/safety combo to reduce false actions when `Space` is hit first. On layer 4, that same thumb key is already `Enter`.

## Layer 4: Navigation, editorial, true numpad

Layer 4 combines navigation, editing flow, and a real numpad block.

- Navigation cluster: `Home`, `End`, arrows, `PgUp`, `PgDn`
- Editorial flow with one hand: `Backspace`, `Enter`, and `Cut/Copy/Paste` on common positions
- This helps keep editing muscle memory even if I switch to a non-QWERTY layout later
- Right side is a true numpad (`KP_0`-`KP_9`, operators, `KP_ENTER`)
- `Ctrl+Tab` is easy to press here (on base layer it is hard/impossible in practice)

![Navigation / Editorial / Numpad](assets/NAV-EDIT-NUM.png)

## Layer 5: Symbols, numbers, function row

Layer 5 puts symbols in the center row because symbols are used more often than numbers. I use the numpad for numbers instead.

- Symbols are prioritized in easy reach
- Number keys are still present
- Function keys are included

![Symbols / Numbers / Function layer](assets/SYM-NUM-FN.png)

## Layer 6: Media, mouse, control layer

Layer 6 is enabled by pressing `MO(4)` + `MO(5)` together.

- Press both `MO` keys, then release left hand:
  - left hand can do mouse movement, wheel, buttons, and volume
- With right hand, keep holding the `MO` key to keep layer 6 active
- Mouse speed can be controlled from this layer (`KC_ACL0/1/2`)
- This layer also contains default layer switches (`DF(2)`, `DF(1)`, `DF(0)`)

![Media and mouse layer](assets/MEDIA.png)

## Gaming layouts

From layer 6, I can switch default layout to gaming layers.

- Switch to gaming default layout
- Switch to alternate gaming default layout
- Use left-thumb mod in gaming to toggle numbers when needed in game

![Gaming layer](assets/GAME.png)
![Alternate gaming layer](assets/GAME-ALT.png)
