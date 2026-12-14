import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=72.11, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    w=55,
    d=20,
    h=144.23,
    corner=5,
    shoulder_r=18,
    stem_w=10.1,
    head_w=19.2,
    eye=15.2,
    big_eye=45,
    lower_z=-44.61,
    upper_z=62.51,
    shoulder_z=0.89,
    groove_w=4,
    groove_l=54,
    groove_z=22.41,
    groove_depth=2.5,
):
    bottom = -h / 2
    top = h / 2
    base_top = shoulder_z - shoulder_r
    sx = stem_w / 2
    head_bottom = upper_z - (top - upper_z)
    outline = s3d.poly(
        [
            (-w / 2 + corner, bottom),
            (w / 2 - corner, bottom),
            s3d.arc((w / 2 - corner, bottom + corner), corner, 270, 360),
            (w / 2, base_top - corner),
            s3d.arc((w / 2 - corner, base_top - corner), corner, 0, 90),
            (sx + shoulder_r, base_top),
            s3d.arc((sx + shoulder_r, shoulder_z), shoulder_r, 270, 180),
            (sx, head_bottom),
            (head_w / 2 - corner, head_bottom),
            s3d.arc((head_w / 2 - corner, head_bottom + corner), corner, 270, 360),
            (head_w / 2, top - corner),
            s3d.arc((head_w / 2 - corner, top - corner), corner, 0, 90),
            (-head_w / 2 + corner, top),
            s3d.arc((-head_w / 2 + corner, top - corner), corner, 90, 180),
            (-head_w / 2, head_bottom + corner),
            s3d.arc((-head_w / 2 + corner, head_bottom + corner), corner, 180, 270),
            (-sx, head_bottom),
            (-sx, shoulder_z),
            s3d.arc((-sx - shoulder_r, shoulder_z), shoulder_r, 0, -90),
            (-w / 2 + corner, base_top),
            s3d.arc((-w / 2 + corner, base_top - corner), corner, 90, 180),
            (-w / 2, bottom + corner),
            s3d.arc((-w / 2 + corner, bottom + corner), corner, 180, 270),
        ]
    )
    rod = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    eye_bore(rod, big_eye, lower_z, d)
    eye_bore(rod, eye, upper_z, d)
    stem_recesses(rod, groove_w, groove_l, groove_z, d, groove_depth)
    return rod


def eye_bore(ob, diameter, height, depth):
    s3d.hole(ob, diameter, on=s3d.Frame((0, -depth / 2, height), normal=(0, 1, 0)))


def stem_recesses(ob, width, length, height, depth, inset):
    front = s3d.Frame((0, -depth / 2, height), normal=(0, -1, 0))
    back = s3d.Frame((0, depth / 2, height), normal=(0, 1, 0))
    s3d.pocket(ob, s3d.rect(width, length, r=0.5), depth=inset, on=front)
    s3d.pocket(ob, s3d.rect(width, length, r=0.5), depth=inset, on=back)
