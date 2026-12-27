// SPDX-License-Identifier: Apache-2.0
#include "m3_depth.hpp"
#include <cassert>
struct Sample {
    float value;
    mutable int reads = 0;
    explicit operator bool() const { return true; }
    int get_width() const { return 2; }
    int get_height() const { return 1; }
    float get_distance(int x, int) const { ++reads; if (x == 1) throw 1; return value; }
};
int main() {
    using m3_vt::detail::point;
    Sample s{1.5f};
    float v;
    assert(!point(false, s, 0, 0, 0.1f, 4, v) && std::isnan(v));
    assert(!point(true, s, 2, 0, 0.1f, 4, v) && !s.reads);
    assert(point(true, s, 0, 0, 0.1f, 4, v) && v == 1.5f);
    assert(!point(true, s, 1, 0, 0.1f, 4, v) && std::isnan(v));
    for (float bad : {0.f, NAN, INFINITY, 5.f}) {
        s.value = bad;
        assert(!point(true, s, 0, 0, 0.1f, 4, v));
    }
}
