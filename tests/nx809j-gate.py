#!/usr/bin/env python3
"""Test NX809J's independent, fail-closed Pixel Essentials packaging gate."""
from pathlib import Path
import os
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as directory:
    work = Path(directory)
    (work / "vendor").mkdir()
    (work / "vendor/pixel-essentials").symlink_to(root, target_is_directory=True)
    (work / "clear.mk").write_text("LOCAL_REQUIRED_MODULES :=\nLOCAL_SRC_FILES :=\n")
    (work / "module.mk").write_text("source.$(LOCAL_MODULE) := $(LOCAL_SRC_FILES)\n")
    (work / "group.mk").write_text("requires.$(LOCAL_MODULE) := $(LOCAL_REQUIRED_MODULES)\n")
    harness = """
my-dir := vendor/pixel-essentials
CLEAR_VARS := clear.mk
BUILD_PREBUILT := module.mk
BUILD_PHONY_PACKAGE := group.mk
TARGET_OUT_PRODUCT := product
TARGET_OUT_SYSTEM_EXT := system_ext
include vendor/pixel-essentials/product.mk
PRODUCT_PACKAGES += $(TEST_ASI)
include vendor/pixel-essentials/Android.mk
rr_pixel_clear_calling := false
include vendor/pixel-essentials/clear-calling.mk
all:
	@echo $(rr_pixel_clear_calling) $(foreach g,$(PRODUCT_PACKAGES),$(requires.$(g)))
"""
    (work / "Test.mk").write_text(harness)
    portable = {"RRPixelExperimentalNx809jFeature", "RRPixelSaturationFeature",
                "RRPixelNetworkFeature", "RRPixelIndicatorsFeature",
                "RRPixelEssentialsVibrationOverlay"}
    forbidden = {"RRPixelAdaptiveFeature", "RRPixelTouchContext", "RRPixelHaptics",
                 "RRGoogleHapticsRuntime", "RRPixelAutoHbmFeature",
                 "RRPixelThermalsFeature", "RRPixelBatteryShareFeature",
                 "RRPixelSmart5gFeature"}
    base = {"TARGET_PRODUCT": "lineage_NX809J", "TARGET_DEVICE": "NX809J",
            "PRODUCT_MANUFACTURER": "nubia", "TARGET_BOARD_PLATFORM": "canoe",
            "TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL": "true"}
    def check(overrides=None, enabled=True, translate=False, disabled=()):
        values = dict(base)
        values.update(overrides or {})
        command = [os.getenv("RR_TEST_MAKE", "make"), "--no-print-directory",
                   "-sf", "Test.mk"] + [f"{key}={value}" for key, value in values.items()]
        result = subprocess.check_output(command, cwd=work, text=True).split()
        assert result[0] == "false", (values, result)
        modules = set(result[1:])
        assert not modules & forbidden, (values, modules & forbidden)
        if not enabled:
            assert not modules, (values, modules)
            return
        actual = modules - {m for m in modules if m.startswith("rr_pe_audio_")
                            or m.startswith("rr_pe_vibration_")}
        expected = portable - set(disabled)
        if translate:
            expected.add("RRPixelLiveTranslateOverlay")
        assert actual == expected, (values, actual, expected)
        audio = [m for m in modules if m.startswith("rr_pe_audio_")]
        vibration = [m for m in modules if m.startswith("rr_pe_vibration_")]
        assert len(audio) == (0 if values.get("TARGET_ENABLE_RR_PIXEL_AUDIO") == "false" else 45)
        assert len(vibration) == (0 if values.get("TARGET_ENABLE_RR_PIXEL_HAPTICS") == "false" else 21)

    check()
    for change in ({"TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL": "false"},
                   {"TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL": ""},
                   {"TARGET_DEVICE": "canoe"}, {"TARGET_DEVICE": "NX809J_extra"},
                   {"TARGET_PRODUCT": "rr_NX809J"}, {"TARGET_PRODUCT": "lineage_canoe"},
                   {"PRODUCT_MANUFACTURER": "Google"}, {"PRODUCT_MANUFACTURER": "other"},
                   {"TARGET_BOARD_PLATFORM": "sun"}, {"TARGET_BOARD_PLATFORM": ""},
                   {"TARGET_DEVICE": "other", "rr_pe_nx809j_experimental": "true"}):
        check(change, enabled=False)
    check({key: "true" for key in ("TARGET_ENABLE_RR_PIXEL_ADAPTIVE",
                                   "TARGET_ENABLE_RR_PIXEL_AUTO_HBM",
                                   "TARGET_ENABLE_RR_PIXEL_THERMALS",
                                   "TARGET_SUPPORTS_PIXEL_BATTERY_SHARE",
                                   "TARGET_SUPPORTS_PIXEL_SMART_5G",
                                   "TARGET_SUPPORTS_PIXEL_CLEAR_CALLING",
                                   "TARGET_ENABLE_RR_PIXEL_LIVE_TRANSLATE")})
    check({"TARGET_ENABLE_RR_PIXEL_LIVE_TRANSLATE": "true",
           "TEST_ASI": "DevicePersonalizationAiAiPrebuiltPixel2025"}, translate=True)
    check({"TEST_ASI": "DevicePersonalizationAiAiPrebuiltPixel2025"})
    check({"TARGET_ENABLE_RR_PIXEL_AUDIO": "false", "TARGET_ENABLE_RR_PIXEL_HAPTICS": "false",
           "TARGET_ENABLE_RR_PIXEL_SATURATION": "false", "TARGET_ENABLE_RR_PIXEL_NETWORK": "false",
           "TARGET_ENABLE_RR_PIXEL_INDICATORS": "false"},
          disabled=portable - {"RRPixelExperimentalNx809jFeature"})
print("Passed 16 NX809J gate cases: exact identity, hardware exclusions, provider and feature opt-outs.")
