import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=155.4, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name, width=38.1, depth=25.4, height=310.79, shaft_d=38.1, shaft_len=238.13, bore_d=12.7
):
    lug_h = height - shaft_len
    shaft_z = 29.98
    lug_center = -height / 2 + lug_h / 2
    lug = s3d.at(s3d.extrude(name, s3d.rect(width, depth), lug_h, both=True), z=lug_center)
    shaft = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_len), z=shaft_z - shaft_len / 2)
    s3d.join(lug, shaft)
    bore_frame = s3d.Frame((0, 0, -126.35), normal=(0, 1, 0))
    s3d.hole(lug, bore_d, on=bore_frame)
    s3d.fillet(lug, 6.35, edges="top")
    return lug
