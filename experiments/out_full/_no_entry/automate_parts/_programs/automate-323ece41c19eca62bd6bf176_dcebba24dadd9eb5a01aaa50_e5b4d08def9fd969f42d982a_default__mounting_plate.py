import math

import sand3d as s3d


def mounting_plate_alone():
    b0 = mounting_plate_body()
    return s3d.assembly("mounting_plate_alone", b0)


def mounting_plate_body():
    return s3d.group(
        "mounting_plate_body",
        s3d.transform(mounting_plate("mounting_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def mounting_plate(
    name, w=140, d=60, t=15, pin_d=5.8, pin_h=11, bore_d=48, bore_depth=3, pattern_r=31.82, cx=14
):
    thickness = t / 5
    spacing = pattern_r * 2 / (2**0.5)
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(w, d), thickness, both=True), z=-t / 2 + thickness / 2
    )
    s3d.hole(plate, bore_d, depth=bore_depth, on=plate.face("top").move(x=cx))
    notch = s3d.at(
        s3d.extrude(name + "_notch", s3d.rect(t / 3, d / 4), thickness),
        x=-w / 2 + t / 6,
        y=d / 2 - d / 8,
        z=-t / 2,
    )
    s3d.cut(plate, notch)
    pins = s3d.at(
        s3d.cylinder(name + "_pin", pin_d, pin_h),
        on=s3d.grid(2, 2, spacing, spacing).move(x=cx),
        z=t / 2 - pin_h,
    )
    s3d.join(plate, pins)
    return plate
