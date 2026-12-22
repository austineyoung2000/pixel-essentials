[![Pixel Essentials for Resurrected Remix](art/heartbeat.gif)](art/banner.png)

# Pixel Essentials

Pixel Essentials integrates Google Pixel features into **Resurrected Remix 17**. It ships with the ROM. Availability depends on the Pixel model, installed Google services and hardware support.

[Supported devices](pixel-gate.mk) · [Build flags](#pixel-essentials-build-flags) · [Maintainer guide](MAINTAINERS.md) · [Test reports](#verification)

## Features

| Feature | Availability and behavior |
| --- | --- |
| [Pixel thermals](tests/THERMALS.md) | Optional thermal limits for RR Game Space profiles under Remixer → Gaming → Game profiles. Defaults to RR. |
| [Auto HBM](auto-hbm/TESTING.md) | RR Settings page with live lux, threshold meter, sunlight status and timing controls under Display → Brightness. Requires Adaptive brightness and supported panel data. |
| [Adaptive Sound](adaptive/ADAPTIVE_SOUND.md) | Opens Google’s speaker calibration settings when Android System Intelligence provides the activity. |
| [Adaptive Touch](adaptive/README.md) | Adjusts touch sensitivity through a compatible Google touch service. Screen protector mode remains independent. |
| [Adaptive Vibration](haptics/README.md) | Adjusts vibration strength for alerts. Requires a verified firmware archive, the Google VICE nanoapp and the framework vibration service. |
| [Live Translate](translate/README.md) | Supports translation in chat apps and Live Captions through Google’s installed providers. Call translation and media dubbing are outside this integration. |
| [Clear Calling](MAINTAINERS.md#clear-calling) | Allows Google’s Device Connectivity Service to show its control on eligible Pixel 7 and newer phones. |
| [Smart 5G](MAINTAINERS.md#smart-5g) | Limits 5G use to save power without changing the preferred network type. Off by default for each SIM. |
| [Advanced network settings](NETWORK.md) | Live cellular and IMS status by SIM, with temporary carrier policy controls on debug builds. |
| [Network indicators](indicators/README.md) | Optional VoLTE, VoWiFi and LTE+ status bar icons. All three start off. The switches leave carrier provisioning and calling settings unchanged. |
| [Battery Share](MAINTAINERS.md#battery-share) | Reverse wireless charging with a configurable cutoff. Requires a working PowerShare service. Pixel 10 and 11 families are excluded. |

## Sounds and vibration patterns

The ROM adds 45 [sounds](audio) and 21 [vibration patterns](vibration) while preserving existing selections.

| Collection | Included | Location |
| --- | ---: | --- |
| Ringtones | 14 | Settings → Sound & vibration → Phone ringtone |
| Notification sounds | 17 | Settings → Sound & vibration → Default notification sound |
| Alarms | 14 | Clock → Alarm → Alarm sound |
| Call vibration patterns | 10 | Ringtone picker on compatible builds |
| Notification vibration patterns | 11 | Notification picker on compatible builds |

## Build integration

Use matching revisions of Pixel Essentials, [Settings](https://github.com/austineyoung2000/packages_apps_Settings) and [frameworks/base](https://github.com/austineyoung2000/frameworks_base). Settings uses the shared Pixel device checks in the framework.

| Build | Pixel Essentials, Settings and frameworks/base | [vendor/rr](https://github.com/austineyoung2000/vendor_rr) |
| --- | --- | --- |
| Stable | `rr-17.0` | `rr-17.0` |
| Development | `rr-17.0-test` | `rr-17.0-test` |

The [included manifest](integration/pixel-essentials.xml) tracks **development**. See the [maintainer guide](MAINTAINERS.md#source-setup) for stable and development setup.

The [build rules](pixel-gate.mk) require a Google product named `rr_<codename>` with a matching device on the Pixel allowlist. Settings and the framework also check the manufacturer and exact device codename at runtime. The genuine Pixel gate is unchanged; hardware-specific integrations cannot be enabled on other OEMs.

### Experimental RedMagic 11 Pro (NX809J)

Only the development branches support this opt-in exception. The final product must be `lineage_NX809J`, device `NX809J`, manufacturer `nubia`, board `canoe`, and `TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL=true`. The NX809J RR product opts in; set the flag to `false` to return to the stock RR selection. `canoe` alone is never sufficient. No Pixel identity or fingerprint spoofing is used.

The experimental feature marker enables the portable saturation control, network status-bar indicators, and read-only per-SIM diagnostics. Bundled sound and generic Android vibration patterns are included (actual patterns depend on vibrator support); optional software color presets require the existing accelerated color-transform/Natural-mode checks. Live Translate is eligible for explicit opt-in only if the verified ASI provider module `DevicePersonalizationAiAiPrebuiltPixel2025` is also shipped. The current minimal GMS tree does not ship it, or the requisite caption provider, so translation remains unavailable out of the box.

Adaptive Sound/Touch/Vibration, Auto HBM, Pixel thermals, Battery Share, Smart 5G, Clear Calling and all carrier-policy overrides stay genuine-Pixel-only. Existing RedMagic HALs, native RR PowerShare and charging/cooling controls remain in charge. See [NX809J testing](tests/NX809J.md).

## Display saturation

Settings → Display → Saturation adjusts color intensity from 0% to 200% per user.
100% removes only this adjustment. Colors and LiveDisplay retain their own settings.
This port uses the PixelParts range and preview interaction inside RR Settings.
It requires matching Settings and frameworks/base changes and replaces the standalone
test app. Do not include a second PixelParts saturation controller.

To test, select a Colors preset, adjust saturation, then change the preset and
LiveDisplay temperature. Check that the percentage survives each change and reboot.
Reset to 100% and verify the preset and temperature are unchanged. On an excluded
product, verify the feature marker and Settings entry are both absent.

## Pixel Essentials build flags

Set product flags before inheriting the RR common product. Set board flags in `BoardConfig.mk`. Use `false` to omit an integration. A build default controls inclusion in the ROM. User preferences can still start off.

| Flag | Location | Default and scope |
| --- | --- | --- |
| `TARGET_ENABLE_RR_PIXEL_AUDIO` | Product | On. Bundled sounds only. |
| `TARGET_ENABLE_RR_PIXEL_HAPTICS` | Product | On. Bundled vibration patterns only. |
| `TARGET_ENABLE_RR_PIXEL_ADAPTIVE` | Product | On. Sound, Touch and Vibration each require their own dependencies. |
| `TARGET_ENABLE_RR_PIXEL_LIVE_TRANSLATE` | Product | On for `shiba`, `husky`, `akita`, `mustang`, `blazer` and `frankel`. Other [eligible Pixel 6 and newer phones](Android.mk) require `true`. |
| `TARGET_ENABLE_RR_PIXEL_THERMALS` | Product | Included on eligible Pixels. Set to `false` to omit. |
| `TARGET_ENABLE_RR_PIXEL_SATURATION` | Product | Enabled on eligible Pixels. Set to `false` to omit the Saturation control and transform. |
| `TARGET_ENABLE_RR_PIXEL_AUTO_HBM` | Product | Included on eligible Pixels. Custom sunlight policy starts off and requires RR-managed HBM. |
| `TARGET_ENABLE_RR_PIXEL_NETWORK` | Product | On for Pixel phones. Temporary carrier policy tests require a debuggable build. |
| `TARGET_ENABLE_RR_PIXEL_INDICATORS` | Product | On for eligible Pixel phones. |
| `TARGET_SUPPORTS_PIXEL_BATTERY_SHARE` | Board | On for eligible phones outside the Pixel 10 and 11 families. Requires PowerShare. |
| `TARGET_SUPPORTS_PIXEL_SMART_5G` | Board | On for [listed 5G phones](Android.mk). Requires a compatible modem and SIM. |
| `TARGET_SUPPORTS_PIXEL_CLEAR_CALLING` | Board | On for [listed phones](clear-calling.mk) with Google’s service. |

## Verification

- **Mustang** — Device logs show [Adaptive Sound calibration](adaptive/ADAPTIVE_SOUND.md), [Adaptive Touch state changes](adaptive/README.md#verification) and [Adaptive Vibration scale changes](haptics/README.md).
- **Pixel 8 series** — The [firmware and build report](tests/PIXEL_8.md) covers Pixel 8, 8 Pro and 8a. Hardware testing is pending.
- **Live Translate** — [Provider checks](translate/README.md) cover service configuration. End-to-end translation on a device is pending.

See [release checks](MAINTAINERS.md#release-checks) for commands and expected results.

## Credits

Clear Calling integration by [Austin Young (EliteDarkKaiser)](https://github.com/austineyoung2000) and [James (Jrcable1)](https://github.com/Jrcable1).

[Asset credits and provenance](NOTICE.md) · [SHA-256 checksums](SHA256SUMS)
