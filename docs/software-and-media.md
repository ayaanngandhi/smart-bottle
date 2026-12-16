# Software and media compatibility

Status: feature targets only; no target-board app test has been completed.

## Operating system

Radxa's download page lists an Android 11 image for ZERO 3 W/E.[1] That listing does not establish current maintenance, Android 14 availability, Play Store/GMS inclusion, Play Protect certification, or compatibility with this LCD/touch assembly. Confirm exact image build and source, boot it on the exact board, and record build fingerprint and update state.

## Google Play and integrity

Google describes Play Protect certification as requiring compatibility testing; only certified devices are eligible to include licensed Google apps such as Play Store.[2][3] Google also documents Play Integrity signals for genuine certified devices and app integrity.[4] These general policies do not tell us whether the proposed board/image passes. Inspect Play Store certification status on the actual installed build and test the intended apps. Do not assume sideloading fixes certification or app restrictions.

## Apple Music

Apple says the Android Apple Music app requires Android 5.0 or later, and its support material describes downloading added music for offline listening.[5][6] This is an app-level minimum and official feature description—not proof of installation, login, DRM, audio output, or offline playback on the ZERO 3W image. Test those on the device.

## YouTube Premium

Google describes offline downloads through the YouTube app for signed-in Premium accounts, with content/region conditions and periodic reconnection rules. Downloaded videos are stored encrypted and viewed in the YouTube app.[7][8] This does not guarantee YouTube app installation or protected playback on the candidate Android image. Verify on-device and comply with the service's terms; do not treat downloads as ordinary video files.

## DRM and video

Android's Media3 documentation describes DRM playback support using Android MediaDrm, but it does not establish the device's Widevine security level, certification, app policy, or service-specific playback quality.[9] Record actual app behavior, resolution, audio, and offline expiration/revalidation conditions.

## Optional terminal/programming/local AI

- Treat terminal tools and programming as experiments: verify an available environment and storage/peripheral needs on the chosen image.
- Local AI is optional. Benchmark a named model/version, quantization, prompt, tokens/sec, memory use, temperature, and energy on the exact hardware. No performance is promised by board specifications alone.

## Sources

[1] https://docs.radxa.com/en/zero/zero3/other-os/android/download
[2] https://www.android.com/certified
[3] https://support.google.com/android/answer/7165974?hl=en
[4] https://developer.android.com/google/play/integrity/overview
[5] https://support.apple.com/en-us/101645
[6] https://support.apple.com/en-us/118288
[7] https://support.google.com/youtube/answer/11977233?hl=en&co=GENIE.Platform%3DAndroid
[8] https://support.google.com/youtube/answer/7381437?hl=en
[9] https://developer.android.com/media/media3/exoplayer/drm
