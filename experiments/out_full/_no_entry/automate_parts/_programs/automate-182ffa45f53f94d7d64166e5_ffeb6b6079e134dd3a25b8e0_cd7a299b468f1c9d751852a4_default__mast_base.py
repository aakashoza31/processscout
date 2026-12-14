import math

import sand3d as s3d


def mast_base_alone():
    b0 = mast_base_body()
    return s3d.assembly("mast_base_alone", b0)


def mast_base_body():
    return s3d.group(
        "mast_base_body",
        s3d.transform(mast_base("mast_base"), x=0, y=0, z=4000, rx=0, ry=0, rz=0),
    )


def mast_base(name, w=4500, d=4500, h=8000, bore_d=2000):
    mast = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(mast, bore_d)
    return mast
