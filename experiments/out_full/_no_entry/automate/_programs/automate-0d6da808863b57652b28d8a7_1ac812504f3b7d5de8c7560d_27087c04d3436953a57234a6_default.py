import math
import sand3d as s3d


def adjustable_mount():
    fixed_sleeve = fixed_sleeve_body()
    sliding_plate = brace(fixed_sleeve, "sliding_plate", x=58.01, y=130.04, z=5.96)
    adjustable_sleeve = sleeve(sliding_plate, "adjustable_sleeve", x=-116, rx=-180)
    return s3d.assembly("adjustable_mount", fixed_sleeve, sliding_plate, adjustable_sleeve)


def brace(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_plate = s3d.at(sliding_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_plate, frame, kind="prismatic", range=(-6, 41))
    return sliding_plate


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_sleeve = s3d.at(adjustable_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_sleeve, frame, kind="prismatic", range=(-5.7, 5.7))
    return adjustable_sleeve


def fixed_sleeve_body():
    flanged_sleeve_1 = s3d.transform(flanged_sleeve("flanged_sleeve_1"), x=58.01, y=130.04, z=28.46, rx=0, ry=0, rz=0)
    return s3d.group("fixed_sleeve", flanged_sleeve_1)


def sliding_plate_body(name):
    sliding_plate_piece = s3d.transform(braced_plate(f"{name}_piece"), x=-58, y=-130.45, z=5, rx=0, ry=0, rz=0)
    return s3d.group(name, sliding_plate_piece)


def adjustable_sleeve_body(name):
    adjustable_sleeve_piece = s3d.transform(flanged_sleeve(f"{name}_piece"), x=0, y=0, z=-22.5, rx=180, ry=0, rz=0)
    return s3d.group(name, adjustable_sleeve_piece)


def flanged_sleeve(name, flange_d=42, flange_t=6, body_d=21, body_l=51, bore_d=12, hole_d=4.5, hole_pitch=22.62):
    flange = s3d.at(s3d.cylinder("flange", flange_d, flange_t), z=-28.5)
    tube = s3d.at(s3d.cylinder("sleeve", body_d, body_l), z=-22.5)
    part = s3d.join(flange, tube)
    s3d.hole(part, bore_d, depth=57, on=(0, 0))
    holes = s3d.grid(2, 2, hole_pitch, hole_pitch)
    s3d.hole(part, hole_d, depth=6, on=holes.move(z=-28.5))
    return part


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
    mounting_bores(plate, bore_d, center_d, bore_pitch, hh - bore_end, bolt_pitch, bolt_d, small_d, small_pitch)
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
        s3d.poly([(half_web, half_height), (half_height - diagonal_offset, half_height), (half_web, tip)]),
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
