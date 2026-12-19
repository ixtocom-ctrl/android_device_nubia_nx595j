#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: 2024 The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

import extract_utils.tools

extract_utils.tools.DEFAULT_PATCHELF_VERSION = '0_17_2'

from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)
from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixups,
    lib_fixups_user_type,
)

namespace_imports = [
    'device/nubia/msm8998-common',
    'hardware/qcom-caf/msm8998',
    'vendor/nubia/msm8998-common',
]

lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
}

blob_fixups: blob_fixups_user_type = {
    'vendor/lib/hw/camera.msm8998.so': blob_fixup()
        .fix_soname()
        .remove_needed('libgui.so')
        .remove_needed('libandroid.so'),
    (
     'vendor/lib/libnubia_effect.so',
     'vendor/lib64/libnubia_effect.so'
    ): blob_fixup()
        .remove_needed('libgui.so'),
    (
     'vendor/lib/libNubiaImageAlgorithm.so',
     'vendor/lib64/libNubiaImageAlgorithm.so',
    ): blob_fixup()
        .remove_needed('libNubiaImageAlgorithm_shim.so')
        .remove_needed('libui_shim.so')
        .remove_needed('libjnigraphics.so')
        .remove_needed('libnativehelper.so')
        .add_needed('libui_shim.so')
        .add_needed('libNubiaImageAlgorithmShim.so'),
    'vendor/lib/libarcsoft_picauto.so': blob_fixup()
        .remove_needed('libandroid.so'),
    'vendor/lib64/libArcsoftAlgorithm.so': blob_fixup()
        .remove_needed('libjnigraphics.so'),
    (
     'vendor/lib/libAltek_AF.so',
     'vendor/lib/libHAFIAFalSDE1.so',
     'vendor/lib/libIAFalSDE1.so',
     'vendor/lib/libIQ_Match_Lib.so',
     'vendor/lib/libSonyIMX318PdafLibrary.so',
     'vendor/lib/libalCMotion.so',
     'vendor/lib/libalParseOTP.so',
     'vendor/lib/libalRnB.so',
     'vendor/lib/libalSDE2.so',
     'vendor/lib/libalSDK.so',
     'vendor/lib/libalSPE.so',
     'vendor/lib/libarcsoft_beautyshot.so',
     'vendor/lib/libarcsoft_beautyshot_image_algorithm.so',
     'vendor/lib/libarcsoft_beautyshot_video_algorithm.so',
     'vendor/lib/libarcsoft_dualcam_refocus.so',
     'vendor/lib/libarcsoft_night_shot.so',
     'vendor/lib/libarcsoft_picauto.so',
     'vendor/lib64/libalParseOTP.so',
     'vendor/lib64/libalRnB.so',
     'vendor/lib64/libalSDE2.so',
     'vendor/lib64/libalSPE.so',
     'vendor/lib64/libAltek_Alignment.so',
     'vendor/lib64/libarcsoft_beautyshot.so',
     'vendor/lib64/libarcsoft_beautyshot_image_algorithm.so',
     'vendor/lib64/libarcsoft_beautyshot_video_algorithm.so',
     'vendor/lib64/libarcsoft_dualcam_refocus.so',
     'vendor/lib64/libarcsoft_night_shot.so',
     'vendor/lib/libvideobokeh.so',
     'vendor/lib/libdualcameraddm.so',
     'vendor/lib64/libdualcameraddm.so',
     'vendor/lib/libmpbase.so',
     'vendor/lib64/libmpbase.so',
     'vendor/lib/liboptizoom.so',
     'vendor/lib64/liboptizoom.so',
     'vendor/lib/libseemore.so',
     'vendor/lib64/libseemore.so',
     'vendor/lib/libts_detected_face_hal.so',
     'vendor/lib64/libts_detected_face_hal.so',
     'vendor/lib/libts_face_beautify_hal.so',
     'vendor/lib64/libts_face_beautify_hal.so',
     'vendor/lib/libubifocus.so',
     'vendor/lib64/libubifocus.so',
     'vendor/lib/libalDU_Utility.so',
     'vendor/lib/libalRnBLV.so',
     'vendor/lib/libarcsoft_high_dynamic_range.so',
     'vendor/lib/libchromaflash.so',
     'vendor/lib/libmmcamera_hdr_gb_lib.so',
     'vendor/lib/libtrueportrait.so',
    ): blob_fixup()
        .replace_needed('libstdc++.so', 'libstdc++_vendor.so'),
    'vendor/lib/libmmcamera_faceproc.so': blob_fixup()
        .clear_symbol_version('__aeabi_memcpy')
        .clear_symbol_version('__aeabi_memset')
        .clear_symbol_version('__gnu_Unwind_Find_exidx'),
    (
     'vendor/lib/libmmcamera_pdaf.so',
     'vendor/lib/libmmcamera_pdafcamif.so',
    ): blob_fixup()
        .add_needed('liblog.so'),
    'vendor/lib/libmmcamera_ppeiscore.so': blob_fixup()
        .replace_needed('libfui.so', 'libgui.so')
        .add_needed('libGLESv2_adreno.so'),
    'vendor/lib/libmmcamera_bokeh.so': blob_fixup()
        .replace_needed('libfui.so', 'libgui.so'),
    'vendor/lib64/hw/nfc_nci.msm8998.so': blob_fixup()
        .binary_regex_replace(b'nfc_nci.bcm2079x', b'nfc_nci\x00bcm2079x'),
}  # fmt: skip

module = ExtractUtilsModule(
    'nx595j',
    'nubia',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device_with_common(
        module, 'msm8998-common', module.vendor
    )
    utils.run()
