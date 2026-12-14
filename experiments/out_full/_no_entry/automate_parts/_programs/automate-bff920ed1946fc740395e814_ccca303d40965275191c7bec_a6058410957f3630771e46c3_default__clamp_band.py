import math

import sand3d as s3d


def clamp_band_alone():
    b0 = clamp_band_body()
    return s3d.assembly("clamp_band_alone", b0)


def clamp_band_body():
    return s3d.group(
        "clamp_band_body",
        s3d.transform(clamp_band("clamp_band"), x=0, y=0, z=99.81, rx=0, ry=0, rz=0),
    )


def clamp_band(name, length=75, outer_d=200, bore_d=199):
    outer = s3d.at(s3d.cylinder("outer", outer_d, length), ry=90, x=-length / 2, z=0.19)
    inner = s3d.at(s3d.cylinder("bore", bore_d, length + 2), ry=90, x=-(length + 2) / 2, z=0.19)
    band = s3d.cut(outer, inner)
    slit = s3d.at(s3d.box("slit", length + 2, 1, outer_d / 2), z=0.19 + outer_d / 4)
    return s3d.cut(band, slit)
