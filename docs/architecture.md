# Architecture and options

Status: options map with desktop compatibility review (2026-12-23); **no final architecture selected and no bench test completed**. Details in `compatibility-review.md`.

## Concept layers

1. **Bottle interface:** cap or adapter; must preserve sealing and must not put electronics or battery in contact with drinking water. Cap/seal dimensions still unmeasured.
2. **Compute:** candidate Radxa ZERO 3W SBC, 65 × 30 mm (official STEP 65.02 × 31.51 × 12.98 mm with header). Exact RAM/eMMC/header/antenna SKU must be chosen; headerless saves ≈ 5.3 mm stack height.[1][3]
3. **Display/input:** candidate Waveshare 2.8inch HDMI LCD (H), 480 × 640, official STEP 66.55 × 57.8 × 15.2 mm. HDMI video; capacitive touch via USB-C (HID) or I²C selector. Manufacturer documents Raspberry Pi/Jetson/Windows, **not Radxa Android**; panel requires a 480 × 640 host mode.[4][5][6]
4. **Power:** single-cell 3.7 V Li-ion/Li-poly concept is not a design. The 3000 mAh 105050 candidate (11.1 Wh) is likely under-rated for a 5 V/2 A–3 A Radxa load (≈ 3.4–5.0 A at 3.7 V, 0.55–0.85 h). Charger, protection, 5 V boost, switching, monitoring and safe enclosure are unresolved.
5. **Software:** native Android is the preferred direction, contingent on Android 11 image quality, touch, GMS/certification, and required apps. Linux remains the fallback.

## Data/control flow

- Touch controller → USB-C (USB mode) to Radxa USB-C 2 host → OS input stack → app/UI. USB-C 2 host is limited to 500 mA per Radxa brief; the display's Power&Touch port draws from it.[3]
- SBC video → Micro HDMI (up to 1080p60) → HDMI cable → LCD; display must run at 480 × 640 — bench check needed to confirm EDID/mode handling.
- Audio → Bluetooth 5.4 or USB-C audio dongle (no 3.5 mm jack on board, no speaker on display).
- Battery/power subsystem → reviewed 5 V rail; no rail design approved here.
- Battery monitor, if selected → explicit telemetry interface → OS service/UI. Battery percentage/runtime must not be inferred from voltage alone without calibration and defined load conditions.

## Main architecture risks

- **Display mode (highest risk):** Waveshare says the host must set 480 × 640 itself; Radxa documents no resolution selector for ZERO 3 Android (older Radxa ZERO docs say the board follows the monitor's reported mode). May need an EDID emulator/forced modeline or fail entirely.[4][5]
- **Touch:** USB HID likely works on Android but is undocumented; I²C needs GPIO + driver. Power draw must stay under the USB-C 2 500 mA limit or the display needs a separate 5 V feed.[3][4]
- **Power:** 11.1 Wh pack + boost efficiency gives < 1 h at full load and > 1C draw; exact cell datasheet needed; charger/boost/power-path not designed.
- **OS/apps:** Android 11 image only; GMS/Play Protect/DRM for Apple Music and YouTube unverified.
- **Mechanical:** official models measure 66.55 × 57.8 × 15.2 display + 12.98 board + 10.2 battery → 42.38 mm stack with 2 mm gaps; 70 × 70 outer enclosure with 2 mm walls impossible (needs ≈ 72 × 63 minimum; recommend 74 × 64 × 48). Connector/plug clearance and bottle seal still unmeasured.
- **Thermal/liquid:** sealed cap with LiPo near an 85 °C-throttling SoC needs measured thermal design and liquid isolation.

## Decision gates

- **Gate A — bench feasibility:** boot Android 11; confirm 480 × 640 HDMI lock, USB touch, audio/network, app installs.
- **Gate B — system electronics:** reviewed 5 V boost/charger/power-path design and protected cell selected with adequate discharge rating.
- **Gate C — mechanical:** final SKU, enclosure fit (≥ recommended envelope), port access, bottle seal separation.
- **Gate D — prototype:** measured charging, temperatures, runtime, failure modes.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[3] https://dl.radxa.com/zero3/docs/hw/3w/radxa_zero_3w_product_brief.pdf
[4] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[5] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[6] https://files.waveshare.com/upload/9/91/2.8inch_HDMI_LCD_%28H%29.zip
[10] https://developer.android.com/google/play/integrity/overview
[11] https://www.android.com/certified
