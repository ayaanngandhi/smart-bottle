# Architecture and options

Status: options map only; no final architecture selected.

## Concept layers

1. **Bottle interface:** cap or adapter; must preserve sealing and must not put electronics or battery in contact with drinking water.
2. **Compute:** candidate Radxa ZERO 3W SBC, 65 × 30 mm per Radxa documentation, with RK3566 and Micro HDMI. Exact RAM/eMMC/header SKU must be chosen from the product brief and supplier listing.[1]
3. **Display/input:** candidate Waveshare 2.8-inch HDMI LCD (H), 480 × 640, HDMI video and capacitive touch through USB-C or I2C depending on configuration. Manufacturer support matrix does not establish compatibility with Radxa Android.[3][4]
4. **Power:** single-cell Li-ion/Li-poly concept is not a design. Charger, protection, regulator, switching, monitoring, and safe enclosure remain unresolved.
5. **Software:** native Android is the preferred direction, contingent on image quality, touch, GMS/certification, and required apps. Alternative Linux direction remains a contingency, not a parallel requirement.

## Data/control flow

- Touch controller → USB or I2C input path → OS input stack → app/UI.
- SBC video output → Micro HDMI cable/adapter → LCD.
- Battery/power subsystem → regulated rails selected from component datasheets; no rail voltage/current is approved here.
- Battery monitor, if selected → explicit telemetry interface → OS service/UI. Battery percentage/runtime must not be inferred from voltage alone without calibration and defined load conditions.

## Main architecture risks

- Display is marketed and documented around Raspberry Pi, Jetson Nano, and PC use; Android-on-Radxa remains unverified.[3][4]
- Radxa's Android image is listed as Android 11, and availability of licensed Google apps/certification is not demonstrated.[2][10][11]
- HDMI plus touch cabling and the display assembly may exceed the envelope; component external dimensions and cable bend radii must be checked in CAD.
- Battery power and heat may dominate volume and safety. Do not design an enclosure around an assumed cell or charger module.

## Decision gates

- **Gate A — bench feasibility:** boot selected OS; confirm display/touch/audio/network and apps.
- **Gate B — system electronics:** reviewed power design and protected cell selected.
- **Gate C — mechanical:** verified part models, tolerance stack-up, water separation, and service access.
- **Gate D — prototype:** measured charging, temperatures, runtime, and failure modes.

## Sources

[1] https://docs.radxa.com/en/zero/zero3
[2] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[3] https://www.waveshare.com/2.8inch-hdmi-lcd-h.htm
[4] https://www.waveshare.com/wiki/2.8inch_HDMI_LCD_(H)
[10] https://developer.android.com/google/play/integrity/overview
[11] https://www.android.com/certified
