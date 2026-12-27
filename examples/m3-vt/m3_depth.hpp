// SPDX-License-Identifier: Apache-2.0
#pragma once
#include <cmath>
#include <librealsense2/hpp/rs_frame.hpp>

namespace m3_vt {
namespace detail {
template<class Frame>
inline bool point(bool approved, const Frame& frame, int x, int y,
                  float near_m, float far_m, float& metres) noexcept {
    metres = NAN;
    if (!approved || !std::isfinite(near_m) || !std::isfinite(far_m) ||
        near_m < 0.001f || near_m > far_m || far_m > 10000 || x < 0 || y < 0) return false;
    try {
        if (!frame || x >= frame.get_width() || y >= frame.get_height()) return false;
        const float m = frame.get_distance(x, y);
        if (!std::isfinite(m) || m < near_m || m > far_m) return false;
        metres = m;
        return true;
    } catch (...) {
        return false;
    }
}
}
/** Project one pre-approved static target from an existing depth frame. */
inline bool depth(bool approved, const rs2::depth_frame& frame, int x, int y,
                  float near_m, float far_m, float& metres) noexcept {
    return detail::point(approved, frame, x, y, near_m, far_m, metres);
}
}
