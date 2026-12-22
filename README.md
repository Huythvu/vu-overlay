# Vu Overlay

Check estimated Ritual and Expedition reward prices and Well of Souls modifier tiers in Path of Exile 2 on Windows 10 or 11 (64-bit).

**[Download the latest installer](https://raw.githubusercontent.com/Huythvu/vu-overlay/downloads/Vu-Overlay-Setup.exe)** · [Portable ZIP](https://raw.githubusercontent.com/Huythvu/vu-overlay/downloads/Vu-Overlay-Portable.zip) · [Version history](https://github.com/Huythvu/vu-overlay/releases)

These links follow the newest published build. For an older version, use the installer or ZIP linked in that version’s release notes. To check a file, compare its SHA-256 with the [latest checksums](https://raw.githubusercontent.com/Huythvu/vu-overlay/downloads/SHA256SUMS.txt).

## Getting started

1. Exit any running copy from the duck icon in the Windows notification area. Run the installer or extract the entire portable ZIP and open **Vu Overlay.exe**.
2. Select **Home → Preview overlay** to try the simulated panels. Set your shortcut on **Home** and your league and display currency in **Settings**. Changes save automatically.
3. Open Favours or Runeshape Combinations in windowed or borderless mode. Press **Ctrl + Shift + R** by default to scan once. Vu detects the open panel. In Ritual, hover over a detected reward to clear the view. To dismiss, press Esc or move off the rewards and press the shortcut again. Rescan after rerolling.

The shortcut captures the active window, even outside the game. Images stay on your computer. The app requests PoE 2 prices from poe.ninja and icons from assets.poe.ninja and web.poecdn.com.

## Abyss · Well of Souls (experimental)

Open **Mechanics → Abyss → Preview overlay** for a simulated reveal. With three English choices visible, use your normal shortcut. Press Esc or the shortcut again to dismiss. Matching runs locally. If Auto shows `?`, try selecting the item type. Max means the highest numeric roll in its tier, including for penalties.

[Versioned tier data](tiers/) refreshes at launch when update checks are enabled. You can also use **Refresh data**. The first release targets PoE 2 1.0. Live OCR and placement still need gameplay verification.

## Expedition

Select **Mechanics → Expedition** to choose stack totals or unit prices and highlight the highest estimate. Use **Preview overlay** to try the layout without opening the game. The preview uses simulated text positions.

With Runeshape Combinations visible, use the same shortcut as Ritual. Windows OCR reads English reward text locally. Keep the title visible for best results. `?` indicates an uncertain match, and unreadable rows may be missed. Verify counts and levels. Left-click outside the panel or on its close button to dismiss prices. Esc and the shortcut still work. Rescan after scrolling. If OCR misses the title, Vu checks for right-aligned stacks and retries unclear rows from the same capture.

The [PathOfExpedition2 OCR examples](https://github.com/iulicafarafrica/PathOfExpedition2/blob/v2.0.3/crates/core/tests/fixtures/ocr-cases.json) (MIT) were used to test row alignment. Live gameplay accuracy remains unverified.

## Price colours

**Auto** shows Exalted (Ex) below 1 Chaos, Chaos (C) below 1 Divine, and Divines (Div) above that. Use **Settings → Price colours and Auto thresholds** to adjust the switches. If the Chaos rate is missing, Vu uses Ex and Div. Upgrades from the previous Exalted default switch to Auto once. Choose a fixed currency under Settings if preferred.

Vu uses poe.ninja exchange values for currencies and gems, and reference listings for uniques and tablets. A converted price does not guarantee a current offer. Verify valuable variants and rolls before trading.

Open **Settings → Price colours and Auto thresholds** to adjust the loot filter-inspired bands for Ritual and Expedition. By default, labels turn red at 50 Exalted. At 1 Divine the label has a red background and at 5 Divine it has a white background. Divine thresholds take priority at the current exchange rate. Unknown prices appear in blue.

## Share a Ritual discovery

Use **Library → Share all local** to queue eligible discoveries. Transient failures retry every five minutes. **Re-identify** marks partial fingerprints of larger items. Hover over the item and use your identify shortcut to save the full shape or correct an existing estimate. A correction cannot remove previously published copies.


Hover over a **?** until its tooltip appears. Press the scan shortcut again to try a local Windows OCR lookup. A single exact English market name updates the unit estimate in place. Move the pointer away to see the result. If the name is unclear, Vu opens manual search. To publish successful tooltip identifications automatically, turn on **Mechanics → Ritual → Auto-share identified rewards**. New installations enable this by default. Upgrades keep your previous setting.

For manual lookup, point at a scanned reward and press **Ctrl + Shift + D**. Change this shortcut or turn off quick lookup under **Mechanics → Ritual → Advanced**. Type the item name or paste copied item text, then select the correct market entry. **Save and share** makes it public without sign-in or review. **Save locally** keeps it on your PC.

- The [submission service](https://vu-ritual-library.glovedjive16.chatgpt.site/) accepts supported catalog IDs and visual fingerprints. No clipboard text, prices or screenshots are submitted. An hourly IP-derived key limits submissions.
- Vu checks the live feed every five minutes and uses the [GitHub library](library/) as a backup. Use **Library → Sync now** for a manual refresh. Disable community matching in **Settings** to use your own discoveries only.
- **≈** marks a learned estimate. **D** marks deferred rewards. Community matches can be wrong. Shared artwork and conflicting identities still need verification.
- Contributions are public, including in Git history. Forgetting a local record leaves shared copies intact. The repository owner can exclude an item by adding its `id:fp` string from [items.json](library/items.json) to [blocked.json](library/blocked.json), or exclude every match for that fingerprint by adding just the `fp` string. The block applies on the next successful sync after GitHub updates its cache.

## Updates

**What’s new** shows one short summary per release and marks updates since your last launch. Closing with X keeps Vu in the tray. Minimize keeps the window on the taskbar.

On v0.6 or later, click **Check for updates**. If prompted to view the release, choose **Later** to stay in Vu. Click **Update & Restart** and confirm. For older versions, exit from the tray before installing manually. From v0.6 onward, **Update & Restart** checks the SHA-256 checksum against the same release commit before launching an update. Portable updates start a new copy beside the old folder. Use the new copy going forward. Preferences and discoveries stay in your Windows profile.

## What can Vu identify?

Vu checks 24 PoE 2 market categories, including Ritual rewards, currencies, Essences, Soul Cores, Runes, Fragments, Breach catalysts and unique items. The number of available categories appears in the app after refresh.

- **?** means you should check the variant yourself. Uncut gems of different levels can share an icon.
- **~** marks a reference price for a unique item. Rolls, sockets and corruption can change its value.
- **ea** means the estimate is per item. Verify the stack count before buying.
- Rare equipment with random modifiers has no automatic estimate.

**Preview build.** Windows may warn about the unsigned installer. Live gameplay accuracy and Windows tray behavior still need verification. Check reward identities, quantities and Tribute costs in game. Unmarked items may be valuable.

Vu Overlay is unofficial. Review [GGG’s developer guidelines](https://www.pathofexile.com/developer/docs) before use. The app includes matching code adapted from [PoE2 Ritual Pricer](https://github.com/Fu11Eg0/poe2-ritual-pricer) under the MIT license. Game artwork belongs to Grinding Gear Games.
