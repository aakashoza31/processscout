import math

import sand3d as s3d


def top_cap_alone():
    b0 = top_cap_body()
    return s3d.assembly("top_cap_alone", b0)


def top_cap_body():
    return s3d.group(
        "top_cap_body",
        s3d.transform(top_cap("top_cap"), x=0, y=0, z=5.5, rx=0, ry=0, rz=0),
    )


def top_cap(name, width=18, height=11, bore_d=4.5, stem_d=8, flange_d=18):
    stem = s3d.at(s3d.cylinder("stem", stem_d, 8), z=-height / 2)
    flange = s3d.at(s3d.cylinder("flange", flange_d, 1), z=height / 2 - 3)
    taper = s3d.at(s3d.cone("taper", flange_d, 2, d2=14), z=height / 2 - 2)
    cap = s3d.join(stem, flange, taper)
    s3d.hole(cap, bore_d)
    return cap
