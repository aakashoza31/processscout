import math

import sand3d as s3d


def frame_brace_alone():
    b0 = frame_brace_body()
    return s3d.assembly("frame_brace_alone", b0)


def frame_brace_body():
    return s3d.group(
        "frame_brace_body",
        s3d.transform(frame_brace("frame_brace"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def frame_brace(name, w=19.05, length=292.1, h=50.8, bore_d=12.7):
    brace = s3d.extrude(name, s3d.rect(w, length), h, both=True)
    s3d.hole(brace, bore_d, on=s3d.local(brace, y=length * 3 / 8, z=0, ry=90))
    return brace
