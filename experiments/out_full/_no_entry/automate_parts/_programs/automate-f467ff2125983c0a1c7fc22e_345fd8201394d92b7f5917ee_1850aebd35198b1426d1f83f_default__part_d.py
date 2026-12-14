import math

import sand3d as s3d


def part_d_alone():
    b0 = part_d_body()
    return s3d.assembly("part_d_alone", b0)


def part_d_body():
    return s3d.group(
        "part_d_body",
        s3d.transform(part_d("part_d"), x=0, y=0, z=3.41, rx=0, ry=0, rz=0),
    )


def part_d(
    name,
    length=10,
    core_d=4.83,
    bore_d=2,
    lobe_d=1,
    outside_r=3.35,
    tooth_width=1.2,
    tooth_depth=1.4,
    flank_angle=10,
    pitch=51,
):
    core = s3d.extrude(name, s3d.circle(core_d), length, both=True)
    core = add_teeth(
        core, length, outside_r, tooth_width, tooth_depth, lobe_d / 2, flank_angle, pitch
    )
    core = s3d.hole(core, bore_d)
    return s3d.at(core, ry=90)


def add_teeth(ob, length, r, width, depth, rounding, angle, pitch):
    top = width - rounding / 2
    low = top - width
    profile = s3d.poly(
        [
            (r - depth, low),
            (r, low + depth * math.tan(math.radians(angle))),
            (r, top),
            (r - depth, top),
        ],
        fillet=rounding,
    )
    tooth = s3d.extrude("tooth", profile, length, both=True)
    return s3d.join(ob, s3d.at(tooth, on=s3d.ring(7, 0, start=90, angle=6 * pitch)))
