import math

import sand3d as s3d


def double_knuckle_leaf_alone():
    b0 = double_knuckle_leaf_body()
    return s3d.assembly("double_knuckle_leaf_alone", b0)


def double_knuckle_leaf_body():
    return s3d.group(
        "double_knuckle_leaf_body",
        s3d.transform(double_knuckle_leaf("double_knuckle_leaf"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def double_knuckle_leaf(name, w=40, h=50, t=10, hole_d=4.5, pin_d=4, bevel=0.5):
    plate_t = t / 2
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h - t), plate_t), y=-t / 2, z=-plate_t)
    s3d.chamfer(plate, bevel)
    lug = hinge_lug(t, w / 4, bevel, pin_d)
    lug = s3d.at(lug, x=(w - t) / 2, y=h / 2 - t / 2)
    twin = s3d.transform(s3d.copy(lug), mirror="x")
    s3d.join(plate, lug, twin)
    mounting_holes(plate, hole_d, plate_t, w, t, bevel)
    return plate


def hinge_lug(d, length, bevel, bore):
    r = d / 2
    root = -r * math.sqrt(3)
    profile = s3d.poly(
        [
            (root, -r),
            (0, -r),
            s3d.arc(center=(0, 0), r=r, start=270, end=510),
            s3d.arc(center=(root, r), r=r, start=-30, end=-90),
        ]
    )
    lug = s3d.extrude("knuckle", profile, length, both=True)
    s3d.chamfer(lug, bevel, edges="top bottom")
    s3d.hole(lug, bore, on=lug.face("top"), csk=(bore + 2 * bevel, 90))
    s3d.hole(lug, bore, on=lug.face("bottom"), csk=(bore + 2 * bevel, 90))
    return s3d.at(lug, rx=90, rz=90)


def mounting_holes(ob, d, thickness, width, hinge_d, bevel):
    radius = (width / 2 - (hinge_d / 2 + 2)) * math.sqrt(2)
    frames = s3d.ring(4, radius, start=45).move(y=-hinge_d / 2)
    s3d.hole(ob, d, on=frames, csk=(d + 2 * bevel, 90))
    lower = s3d.ring(
        4, radius, start=45, on=s3d.Frame((0, -hinge_d / 2, -thickness), normal=(0, 0, -1))
    )
    s3d.hole(ob, d, on=lower, csk=(d + thickness - bevel * 2, 90))
