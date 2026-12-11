# Asset credits

## Original resources created for version 1.0

| Files | Creation and adaptations |
|---|---|
| `sprites/monsters/Monsters.png`, `sprites/monsters/Monsters_shade.png` | Programmatically drawn geometric creatures and player frames using Pygame primitives. Each sheet follows the existing order of 16 monster IDs. The four edge markers map to the top, right, bottom and left combat colors. Red, green and blue identify color IDs 1, 2 and 3. Gray identifies a side with no combat color. |
| `sprites/backgrounds/TS_back.png`, `Game_back.png`, `Win_back.png` | Programmatically drawn pixel-art backdrops. Board cells and hand guides align with the existing game coordinates. |
| `sprites/GUI/Game_title.png`, `Start_button.png`, `Exit_button.png`, `Pointer.png`, `music_onoff.png`, `sfx_onoff.png`, `hover_monster.png`, `sel_monster.png`, `cursor.png` | Programmatically drawn title, buttons, toggles, highlight frames and cursor. The images retain the required frame sizes and state order. |
| `sprites/GUI/font.png` | Hand-defined pixel glyph masks drawn programmatically in the character order expected by the game, with small-cap letterforms, digits, punctuation and Portuguese accented glyphs. |
| `sfx/Select.wav`, `Confirm.wav`, `Cancel.wav` | Original 44.1 kHz, 16-bit mono PCM effects synthesized from enveloped sine tones. Selection uses a single pulse, confirmation rises, and cancellation falls. |

These assets were created for version 1.0 from geometric primitives, pixel masks, and synthesized tones. The previous assets supplied compatibility specifications only. No standalone license is declared for these new assets.

## Third-party music

| Included file | Work and author | Source and dedication | Changes |
|---|---|---|---|
| `music/main_music.ogg` | “Magic Puzzle In-Game 1” by MintoDog | [Author's OpenGameArt release](https://opengameart.org/content/magic-puzzle-in-game-1) · [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/) | The source Ogg was renamed to the filename expected by the game. The audio was neither edited nor re-encoded. |

The CC0 dedication applies to the music track. The project as a whole has no general license.
