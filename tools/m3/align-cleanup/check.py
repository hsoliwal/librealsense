# SPDX-License-Identifier: Apache-2.0
"""Exercise the shipped sample with observable device and GUI substitutes."""
import contextlib,io,runpy,sys
from pathlib import Path
from types import SimpleNamespace as NS
from unittest.mock import patch
import numpy as np
import cv2

def check(path,fail):
    events=[]
    error=RuntimeError(fail)
    def invoke(name,value=None):
        events.append(name)
        if name==fail:raise error
        return value
    depth=np.array([[0,500,1000,1001]],dtype=np.uint16)
    rgb=np.full((1,4,3),60,dtype=np.uint8)
    frames=NS(get_depth_frame=lambda:NS(get_data=lambda:depth),
              get_color_frame=lambda:NS(get_data=lambda:rgb))
    dev=NS(sensors=[NS(get_info=lambda name:'RGB Camera')],
           get_info=lambda name:'test',first_depth_sensor=lambda:NS(
               get_depth_scale=lambda:invoke('scale',0.001)))
    profile=NS(get_device=lambda:dev)
    pipe=NS(start=lambda config:invoke('start',profile),
            stop=lambda:invoke('stop'),wait_for_frames=lambda:invoke('wait',frames))
    fake=NS(pipeline=lambda:pipe,pipeline_wrapper=lambda p:p,
            config=lambda:NS(resolve=lambda p:profile,enable_stream=lambda *args:None),
            camera_info=NS(name=1,product_line=2),stream=NS(color=1,depth=2),
            format=NS(z16=0,bgr8=1),align=lambda stream:invoke('align',NS(process=lambda f:f)))
    def show(title,img):
        if img.shape!=(1,8,3) or img[0,:4,0].tolist()!=[153,60,60,153]:
            raise AssertionError('clipping changed')
        invoke('render')
    with patch.dict(sys.modules,{'pyrealsense2':fake}), patch.multiple(
            cv2,namedWindow=lambda *x:None,imshow=show,waitKey=lambda _:27,
            destroyAllWindows=lambda:None), contextlib.redirect_stdout(io.StringIO()):
        try:runpy.run_path(str(path),run_name='__main__')
        except RuntimeError as exc:
            if exc is not error:raise
        else:
            if fail:raise AssertionError('exception swallowed')
    wanted=0 if fail=='start' else 1
    ok=events.count('stop')==wanted and (not wanted or events[-1]=='stop')
    print('PASS' if ok else 'LDD_DIVERGE',fail or 'normal','->'.join(events),'expected stops',wanted)
    return ok
if __name__=='__main__':
    root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
    cases=[check(root/'wrappers/python/examples/align-depth2color.py',f)
           for f in ('start','scale','align','wait','render',None)]
    sys.exit(0 if all(cases) else 1)
