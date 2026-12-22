# SPDX-License-Identifier: Apache-2.0
# Only inherited from lineage_NX809J.mk. The final source and feature gates
# independently validate device, manufacturer, product and board.
ifeq ($(TARGET_PRODUCT),lineage_NX809J)
ifeq ($(TARGET_ENABLE_RR_PIXEL_NX809J_EXPERIMENTAL),true)
ifneq ($(TARGET_ENABLE_RR_PIXEL_COLOR_PRESETS),false)
_rr_nx809j_color_overlay := frameworks/base/rr/pixel-colors/overlay
ifneq ($(wildcard $(_rr_nx809j_color_overlay)/frameworks/base/core/res/res-rr-pixel/values/rr_pixel_colors.xml),)
PRODUCT_PACKAGE_OVERLAYS += $(_rr_nx809j_color_overlay)
PRODUCT_ENFORCE_RRO_EXCLUDED_OVERLAYS += $(_rr_nx809j_color_overlay)
endif
_rr_nx809j_color_overlay :=
endif
endif
endif
