import math

import sand3d as s3d


def support_link_alone():
    b0 = support_link_body()
    return s3d.assembly("support_link_alone", b0)


def support_link_body():
    return s3d.group(
        "support_link_body",
        s3d.transform(support_link("support_link"), x=0, y=0, z=10.51, rx=0, ry=0, rz=0),
    )


def support_link(
    name, length=31.27, width=10.27, height=21.02, thickness=4.6, foot_t=5, pitch=23, bore=4.5
):
    cx = 0.36
    cy = -0.89
    bottom = -height / 2
    rear = width / 2
    front = -2.89
    crown_r = 3
    crown_z = height / 2 - crown_r
    left = -pitch / 2 + 0.11
    right = left + pitch
    lr = (length - pitch) / 2 + 0.1
    rr = length - pitch - lr
    foot = make_foot(name, left, right, cy, lr, rr, front, bottom, foot_t)
    s3d.hole(foot, bore, on=s3d.grid(2, 1, pitch).move(x=(left + right) / 2, y=cy))
    outline = s3d.poly(
        [
            (front, bottom + 1),
            (front, crown_z),
            s3d.arc(center=(front + crown_r, crown_z), r=crown_r, start=180, end=90),
            (rear - crown_r, height / 2),
            s3d.arc(center=(rear - crown_r, crown_z), r=crown_r, start=90, end=0),
            (rear, bottom),
            (front + 1, bottom),
        ]
    )
    upright = s3d.extrude(
        "upright", outline, thickness, both=True, on=s3d.Frame((cx, 0, 0), normal=(1, 0, 0))
    )
    upright = slot_bore(upright, cx + thickness / 2, 1, 5.18, 4.25, 4, thickness)
    braces = make_brace(cx, thickness, front, rear, bottom, foot_t)
    return s3d.join(foot, upright, braces)


def slot_bore(ob, x, y, z, d, travel, depth):
    return s3d.pocket(
        ob,
        s3d.slot(d + travel, d),
        depth=depth,
        on=s3d.Frame((x, y, z), normal=(1, 0, 0)).turn(rz=90),
    )


def make_foot(name, left, right, cy, lr, rr, front, z, t):
    profile = s3d.poly(
        [
            s3d.arc(center=(left, cy), r=lr, start=90, end=310),
            (-6, front),
            (6.5, front),
            s3d.arc(center=(right, cy), r=rr, start=230, end=450),
        ]
    )
    ob = s3d.extrude(name, profile, t)
    ob = s3d.chamfer(ob, 1, edges="bottom")
    return s3d.at(ob, z=z)


def make_brace(cx, t, front, rear, bottom, rise):
    overlap = 0.01
    inner = cx + t / 2 - overlap
    outer = cx + t / 2 + rise
    profile = s3d.poly(
        [
            (inner, bottom + overlap),
            (outer, bottom + overlap),
            (outer, bottom + rise),
            (inner, bottom + 2 * rise),
        ]
    )
    half = s3d.extrude(
        "gusset", profile, rear - front, on=s3d.Frame((0, rear, 0), normal=(0, -1, 0))
    )
    plan = s3d.poly(
        [
            (inner, front),
            (outer, front + 3.5),
            (outer, rear - 2),
            (inner + 2, rear - 2),
            (inner, rear),
        ]
    )
    trim = s3d.at(s3d.extrude("gusset_plan", plan, 2 * rise + overlap), z=bottom)
    half = s3d.intersect(half, trim)
    other = s3d.transform(s3d.copy(half), mirror="x", x=2 * cx)
    return [half, other]
