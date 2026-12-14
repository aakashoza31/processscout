import math

import sand3d as s3d


def gear_support_alone():
    b0 = gear_support_body()
    return s3d.assembly("gear_support_alone", b0)


def gear_support_body():
    return s3d.group(
        "gear_support_body",
        s3d.transform(gear_support("gear_support"), x=0, y=0, z=12.5, rx=0, ry=0, rz=0),
    )


def gear_support(name, w=80, length=200, t=25, bore_d=40, bore_depth=15):
    radius = w / 2
    end_y = length / 2 - radius
    body = s3d.at(s3d.extrude(name, s3d.rect(w, length - radius), t, both=True), y=-radius / 2)
    end = s3d.at(s3d.cylinder("rounded_end", w, t), y=end_y, z=-t / 2)
    body = s3d.join(body, end)
    return bottom_bore(body, bore_d, bore_depth, end_y, -t / 2)


def bottom_bore(body, diameter, depth, y, z):
    opening = s3d.Frame((0, y, z), normal=(0, 0, -1))
    return s3d.hole(body, diameter, depth=depth, on=opening)
