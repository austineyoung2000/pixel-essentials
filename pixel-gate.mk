# SPDX-License-Identifier: Apache-2.0
# Evaluate only after Android resolves the final product and manufacturer.
# These names match the Pixel display preset allowlist. Do not accept board aliases.
rr_pe_devices := \
    sailfish marlin walleye taimen \
    blueline crosshatch sargo bonito \
    flame coral sunfish bramble redfin \
    oriole raven bluejay panther cheetah lynx felix tangorpro \
    shiba husky akita tokay caiman komodo comet tegu \
    frankel blazer mustang rango stallion \
    cubs grizzly kodiak yogi

rr_pe_eligible := false
ifeq ($(words $(TARGET_DEVICE)),1)
ifneq ($(filter $(rr_pe_devices),$(TARGET_DEVICE)),)
ifeq ($(TARGET_PRODUCT),rr_$(TARGET_DEVICE))
ifeq ($(words $(PRODUCT_MANUFACTURER)),1)
ifneq ($(filter Google google GOOGLE,$(PRODUCT_MANUFACTURER)),)
rr_pe_eligible := true
endif
endif
endif
endif
endif
rr_pe_devices :=

# Separate experimental portable-feature path. Never change rr_pe_eligible:
# canoe alone is a board platform, not a device identity. Force the derived
# value so a command-line assignment cannot bypass the exact product checks.
override rr_pe_nx809j_experimental := false
ifeq ($(TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL),true)
ifeq ($(TARGET_PRODUCT),lineage_NX809J)
ifeq ($(TARGET_DEVICE),NX809J)
ifeq ($(PRODUCT_MANUFACTURER),nubia)
ifeq ($(TARGET_BOARD_PLATFORM),canoe)
override rr_pe_nx809j_experimental := true
endif
endif
endif
endif
endif
