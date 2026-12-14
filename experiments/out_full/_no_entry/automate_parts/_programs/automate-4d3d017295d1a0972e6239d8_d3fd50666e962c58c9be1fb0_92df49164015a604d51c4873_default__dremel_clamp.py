import math

import sand3d as s3d


def dremel_clamp_alone():
    b0 = dremel_clamp_body()
    return s3d.assembly("dremel_clamp_alone", b0)


def dremel_clamp_body():
    return s3d.group(
        "dremel_clamp_body",
        s3d.transform(dremel_clamp("dremel_clamp"), x=0, y=0, z=20.5, rx=0, ry=0, rz=0),
    )


def dremel_clamp(name, w=60, t=12, h=41, bore_d=29, bore_z=5.5):
    body = s3d.extrude(name, s3d.rect(w, t), h, both=True)
    bore_frame = s3d.local(body, z=bore_z, rx=90)
    s3d.hole(body, bore_d, on=bore_frame)
    return body
