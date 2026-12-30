# SPDX-License-Identifier: Apache-2.0
"""Move alignment setup into the sample's existing cleanup scope."""
from pathlib import Path
from textwrap import indent
import sys,subprocess
source=Path(sys.argv[1])/'wrappers/python/examples/align-depth2color.py'
before=source.read_text()
def blob(s):
    return subprocess.check_output(['git','hash-object','--stdin'],input=s.encode()).decode().strip()
anchor='profile = pipeline.start(config)\n\n'
comment='# Getting the depth sensor'
loop='# Streaming loop\n'
header,body=before.split(anchor)
old='        # frames.get_depth_frame() is a 640x360 depth image'
new='        # Both streams were requested at 640x480.'
if body.startswith('try:\n    '+comment):
    setup,main=body[5:].split('    '+loop)
    canonical=header+anchor+''.join(s[4:] if s.startswith('    ') else s for s in setup.splitlines(keepends=True))+loop+'try:\n'+main.replace(new,old)
else:
    canonical=before
if blob(canonical)!='04fb13b1e9498ae574cdbe901ea722fd92030ab0':
    raise ValueError('input drift')
setup,main=canonical.split(anchor)[1].split(loop+'try:\n')
after=header+anchor+'try:\n'+indent(setup+loop,'    ')+main.replace(old,new)
compile(after,str(source),'exec')
if before!=after:source.write_text(after)
print('align-depth2color',blob(before),'->',blob(after),'changed',before!=after)
