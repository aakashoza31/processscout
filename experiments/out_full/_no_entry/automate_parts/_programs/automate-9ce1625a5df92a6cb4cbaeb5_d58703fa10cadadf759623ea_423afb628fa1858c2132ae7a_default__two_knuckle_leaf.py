import math

import sand3d as s3d


def two_knuckle_leaf_alone():
    b0 = two_knuckle_leaf_body()
    return s3d.assembly("two_knuckle_leaf_alone", b0)


def two_knuckle_leaf_body():
    return s3d.group(
        "two_knuckle_leaf_body",
        s3d.transform(two_knuckle_leaf("two_knuckle_leaf"), x=0, y=0, z=22.19, rx=0, ry=0, rz=0),
    )


def two_knuckle_leaf(
    name,
    width=171.69,
    length=292,
    thickness=8,
    barrel_d=41,
    bore_d=25,
    barrel_length=54.4,
    pitch=116.8,
    plate_width=125,
    plate_z=-9,
    axis_x=63.66,
    fixing_d=24,
    fixing_pitch=116,
    fixing_x=-27.84,
    stagger=28,
):
    left = -width / 2
    edge = left + plate_width
    leaf = s3d.at(
        s3d.extrude(name, s3d.rect(plate_width, length, r=2), thickness, both=True),
        x=left + plate_width / 2,
        z=plate_z,
    )
    curl = curled_knuckle(barrel_d, bore_d, barrel_length, edge - axis_x, plate_z, thickness)
    curl = s3d.at(curl, x=axis_x, y=pitch / 2 + barrel_length / 2, rx=90)
    twin = s3d.transform(s3d.copy(curl), mirror="y")
    s3d.join(leaf, curl, twin)
    fixing_holes(leaf, fixing_d, thickness, fixing_pitch, fixing_x, stagger)
    return leaf


def curled_knuckle(outer_d, inner_d, length, edge, z, t):
    outer = outer_d / 2
    inner = inner_d / 2
    a = 250
    b = 190
    c = -120
    outline = s3d.poly(
        [
            (edge, z - t / 2),
            (outer * math.cos(math.radians(a)), outer * math.sin(math.radians(a))),
            s3d.arc((0, 0), outer, start=a, end=b + 360),
            (inner * math.cos(math.radians(b)), inner * math.sin(math.radians(b))),
            s3d.arc((0, 0), inner, start=b, end=c),
            (edge, z + t / 2),
        ]
    )
    return s3d.extrude("curl", outline, length)


def fixing_holes(leaf, d, t, pitch, x, stagger):
    ends = s3d.grid(1, 2, 0, 2 * pitch).move(x=x, z=-5)
    s3d.hole(leaf, d, csk=(d + t, 2 * math.degrees(math.atan(0.5))), on=ends)
    s3d.hole(
        leaf, d, csk=(d + t, 2 * math.degrees(math.atan(0.5))), on=s3d.Frame((x - stagger, 0, -5))
    )
