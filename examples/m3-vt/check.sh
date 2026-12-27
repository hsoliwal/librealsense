#!/bin/sh
# SPDX-License-Identifier: Apache-2.0
set -eu
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
sdk=$(CDPATH= cd -- "${1:-$here/../..}" && pwd)
(cd "$sdk" && sha256sum -c -) <<'PINS'
9ff22e4b4c190a3544846b5ae43404a1586d3b9253a81d98458986e21b125e31  include/librealsense2/hpp/rs_frame.hpp
596c84b53e480617ee464b6b0ac2a36367de22ef6f9a52d5a6f2535b186a61a7  include/librealsense2/hpp/rs_types.hpp
e407ba4f62d033b4ad700267fcc76d0491eb583c7ef670aa2325bd1874f27475  include/librealsense2/rs.h
306393f1d64eec7e72874ecb712a37588600750797d21efc779f3b9d00a23737  include/librealsense2/rsutil.h
abb92e1fba897d922463b9aa045bbe91cfbd607895b8e21b9ec2617ae27a94b8  include/librealsense2/h/rs_types.h
911699667b066b334368ff5a4d71f3b0da4149cf21ca0918eccdfd4987a23d21  include/librealsense2/h/rs_option.h
1a4c6ac251a76aedcf10261d371ba71f6040e5331007129a989500e5d39c21a3  include/librealsense2/h/rs_safety_sensor.h
67ded3ff58f71bfe8013e53df8c2689b8f81bf89c6fac44a405898ed0767555e  include/librealsense2/h/rs_eth_config.h
8db82d50bca74a46f8d9f6e755efa43304b6eaad4e4c926e4a456892b72547da  include/librealsense2/h/rs_nn.h
b0d892ab02af5ec007fe2c7a9d702e395c0d16a37dfff9627bcf3628aa36defd  include/librealsense2/h/rs_rum.h
0479003245601bdf8cb619909e7e27883cca621c0b4f5f48842b42b657ccbd79  include/librealsense2/h/rs_composite_option.h
5bb2dab2a5149e756d2cd74fe4ed612f68a0dcdc7f22a0a81be8107b1c0fbbbc  include/librealsense2/h/rs_temporal_filter_dpp.h
2837c953f8bcdac6c1b41b6d7053f907605f8f014ab6636a2c32d03ac8d381d0  include/librealsense2/h/rs_hdrd_control.h
fbe679f67abfe6c19f06de9942175703e875c402fb458c1a2834c37e80ac358d  include/librealsense2/h/rs_decimation_filter_dpp.h
852863be51e7c518b38655cc74e59f7e9685408b0e9417dcb7348bc519dee1e2  include/librealsense2/h/rs_config.h
5c8f9f3f0b7d4e0d1b0aa7f7c2d8a5e49844e234e7074a1c1b078a599509431b  include/librealsense2/h/rs_context.h
94574aa47427fa3628f51825b538e00f854535e00e618a718ff5af17f94a5306  include/librealsense2/h/rs_device.h
ce8f02d32f7b753f6fb702fc51c117ad92f8f34c739057cb237b13f6c76bec5c  include/librealsense2/h/rs_frame.h
e6c8fd68ae31e998b7c68a5c4960d84046f99b51e783a5ee7ed00d3736dd7d44  include/librealsense2/h/rs_processing.h
e0708e1de88110e10d90f2e9a330d6139ab528d41897c1c98951a585a4e743f5  include/librealsense2/h/rs_record_playback.h
56e4ab330c48ef14097e59c506695134270a22eadaf34f7f26a588dc650cc907  include/librealsense2/h/rs_sensor.h
1566783084f0f2f32245a5112022b99bb4cf4aadedcd2a8bc9d9be228be2bde7  include/librealsense2/h/rs_pipeline.h
29fdda3a33e0ebe74ad5ef58592e013e24e9715ff4eccbd4776a11553caca64f  include/librealsense2/h/rs_dpp_header.h
PINS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

c++ -std=c++17 -Wall -Wextra -Werror -I"$tmp" -isystem "$sdk/include" "$here/test.cpp" -o "$tmp/check"
"$tmp/check"
echo "PASS REALSENSE synthetic host checks"
