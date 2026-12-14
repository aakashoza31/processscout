import math

import sand3d as s3d


def braced_plate_alone():
    b0 = braced_plate_body()
    return s3d.assembly("braced_plate_alone", b0)


def braced_plate_body():
    return s3d.group(
        "braced_plate_body",
        s3d.transform(braced_plate("braced_plate"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def braced_plate(
    name,
    w=219,
    h=301.1,
    t=10,
    rim=13,
    web=16,
    diagonal_offset=9.8,
    neck=173.4,
    corner_r=5,
    bore_d=21,
    center_d=10.2,
    bore_pitch=116,
    bore_end=20.1,
    bolt_pitch=23,
    bolt_d=4.2,
    small_d=3.2,
    small_pitch=16,
):
    hw, hh = w / 2, h / 2
    shoulder = -hh + w
    mid = shoulder - hw
    xe = hw - rim
    yl, yh = -hh + rim, shoulder - rim
    a = web / 2
    plate = s3d.extrude(
        name,
        s3d.poly(
            [
                (-hw, -hh),
                (hw, -hh),
                (hw, shoulder),
                (neck / 2, shoulder),
                (neck / 2, hh),
                (-neck / 2, hh),
                (-neck / 2, shoulder),
                (-hw, shoulder),
            ],
            fillet=corner_r,
        ),
        t,
        both=True,
    )
    brace_bays(plate, xe, yh - mid, a, diagonal_offset, mid, t)
    mounting_bores(
        plate, bore_d, center_d, bore_pitch, hh - bore_end, bolt_pitch, bolt_d, small_d, small_pitch
    )
    s3d.hole(
        plate,
        small_d,
        on=s3d.grid(2, 2, w - 2 * corner_r, w - 2 * corner_r, on=s3d.Frame((0, mid, 0))),
    )
    s3d.hole(plate, small_d, on=(0, shoulder - corner_r))
    return plate


def brace_bays(plate, extent, half_height, half_web, diagonal_offset, mid, thickness):
    tip = half_web + diagonal_offset
    top = s3d.extrude(
        "top_bay",
        s3d.poly(
            [(half_web, half_height), (half_height - diagonal_offset, half_height), (half_web, tip)]
        ),
        thickness * 2,
        both=True,
    )
    side = s3d.extrude(
        "side_bay",
        s3d.poly([(extent, half_web), (extent, extent - diagonal_offset), (tip, half_web)]),
        thickness * 2,
        both=True,
    )
    top_pair = s3d.join(top, s3d.transform(s3d.copy(top), mirror="x"))
    side_pair = s3d.join(side, s3d.transform(s3d.copy(side), mirror="x"))
    tools = s3d.join(top_pair, side_pair)
    tools = s3d.join(tools, s3d.transform(s3d.copy(tools), mirror="y"))
    s3d.cut(plate, s3d.at(tools, y=mid))


def mounting_bores(
    plate,
    diameter,
    center_diameter,
    pitch,
    y,
    bolt_pitch,
    bolt_diameter,
    small_diameter,
    small_pitch,
):
    centers = s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, 0)))
    s3d.hole(plate, diameter, on=centers)
    for frame in centers:
        s3d.hole(plate, bolt_diameter, on=s3d.grid(2, 2, bolt_pitch, bolt_pitch, on=frame))
    s3d.hole(plate, center_diameter, on=(0, y))
    s3d.hole(plate, small_diameter, on=s3d.ring(4, small_pitch / 2, on=s3d.Frame((0, y, 0))))
