<!-- SPDX-License-Identifier: Apache-2.0 -->
# RealSense depth projection

Include `m3_depth.hpp` in a C++17 application linked with librealsense. Pass `m3_vt::depth` one authorized, existing `rs2::depth_frame`, a reviewed static target pixel and a calibrated inclusive range in metres. Its `get_distance` return is already in metres. The function retains no frame, image or target coordinate. Reject stale or misregistered frames before calling. A single depth value cannot certify obstacle clearance.

The caller must supply current scope and purpose authorization. This optional example starts no collection and provides no publication authority.

## Offline check

Run `sh examples/m3-vt/check.sh` from a [pinned source checkout](https://github.com/realsenseai/librealsense/tree/50d06ec64d2c9b3d857ba0a1cb9cd04a38ef2160) containing this example. Alternatively, pass the SDK checkout path as the first argument to `check.sh`. Requires a host compiler, `sha256sum` and original source line endings.

The check compiles the typed wrapper against the actual SDK headers and executes its shared logic using a synthetic frame, including out-of-bounds and SDK exception cases. No SDK binary, device or camera session runs.
