# Sound credits (assets/audio)

Copied from docs/audio_samples/ (owner-approved picks, 2026-11-08; spec docs/superpowers/specs/2026-11-08-sound.md),
converted to mono Ogg Vorbis ~96 kbps. All files are CC0 or made by us in code; no attribution is required, but the
game's credits page will still name Kenney, rubberduck and Sparklin Labs (Superpowers).

| File | Source | Licence |
|---|---|---|
| bow_shot.ogg | Superpowers asset pack, western-fps-2d "arrow" (Sparklin Labs), via github.com/EternityForest/Free-SFX | CC0 |
| arrow_hit.ogg | rubberduck, SFX100 "hit_01" (OpenGameArt), via github.com/EternityForest/Free-SFX | CC0 |
| crit_hit.ogg | mix by tools/audio/crit_mix.py of rubberduck blade_03, metal_sheet_03, bang_05 (OpenGameArt, via EternityForest/Free-SFX) and Kenney Impact Sounds impact_punch_heavy_000 (via github.com/Boyquotes/kenney-impact-sounds-for-godot) | CC0 |
| pickup.ogg | ranat, two notes up — ours (tools/audio/sfx_set5.py + Thai synth) | ours |
| ui_button.ogg | rubberduck, SFX100 "switch_01" (OpenGameArt), via EternityForest/Free-SFX | CC0 |
| ui_bag_open.ogg | Kenney RPG Audio "cloth_1" (Kenney port on GitHub) | CC0 |
| ui_notify.ogg | ranat struck twice — ours (tools/audio/sfx_set5.py) | ours |
| ranat_coin.ogg, ranat_chest.ogg, gong_levelup.ogg, gong_warp.ogg | ours, tools/audio/thai_synth.py (seeded; 7-tone equal Thai tuning) | ours |
| monsters/<kind>_{hurt,die}_<a..e>.ogg | ours, tools/audio/animal_synth.py (wolf, boar, deer, kongkoi, shroom, viper) and tools/audio/monkey_synth.py (macaque) | ours |

## assets/audio/dec/ (set B, 2026-12-03)
Generated with PixelLab (create_sound_effect / create_music) on the owner's subscription; licence per PixelLab
Terms of Service (https://pixellab.ai/termsofservice). Not yet downloaded into the repo: the list with ids, prompts and
links is assets/audio/dec/manifest.json, fetch + convert with tools/decart/fetch_audio.sh. Nobody has listened to them
yet: check by ear before use.

| File | Source | Licence |
|---|---|---|
| sfx/monsters/<monster>_{cry,hurt,die}.ogg (naga_noi, krasue, krahang, yaksha, crystal_bat, stone_scorpion, swamp_croc, poison_toad), sfx/monsters/boss_naga_{roar_1,roar_2,hurt,die}.ogg | PixelLab create_sound_effect | PixelLab ToS |
| sfx/step_{grass,wood,stone,cave,water}.ogg, chest_open, door_open, water_splash, crystal_chime, ui_click_wood, ui_click_metal, ui_confirm, ui_cancel, ui_panel_open, coin_pickup, item_pickup, quest_complete, warp_teleport, crystal_break, waterfall_loop, amb_{village_day,cave,forest,night}, smith_hammer, talk_blip, shop_buy, craft_loom, rice_pound, temple_bell | PixelLab create_sound_effect | PixelLab ToS |
| music/{village_theme,cave_ambience,forest_explore,boss_naga,victory_sting,title_guild,village_night,battle_field,naga_temple,market_shop,cave_explore,memory_sad}_{a,b}.ogg | PixelLab create_music (2 takes each) | PixelLab ToS |
