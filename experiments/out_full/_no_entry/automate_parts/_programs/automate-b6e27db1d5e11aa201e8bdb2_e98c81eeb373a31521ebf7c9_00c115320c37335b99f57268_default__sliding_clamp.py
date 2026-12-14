import math

import sand3d as s3d


def sliding_clamp_alone():
    b0 = sliding_clamp_body()
    return s3d.assembly("sliding_clamp_alone", b0)


def sliding_clamp_body():
    return s3d.group(
        "sliding_clamp_body",
        s3d.transform(sliding_clamp("sliding_clamp"), x=0, y=0, z=7.12, rx=0, ry=0, rz=0),
    )


def sliding_clamp(
    name,
    w=23.09,
    t=3.09,
    h=14.25,
    pitch=1,
    tooth_depth=0.75,
    front=0.5,
    rail_h=3.25,
    bore=3.1,
    hole_pitch=16,
    notch=4,
):
    height = h - 0.25
    width = w - 0.09
    rear = -(t - 0.09) / 2
    root = rear + tooth_depth
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(width, front - root), height, both=True), y=(front + root) / 2
    )
    plate = back_teeth(plate, width, height, pitch, root, tooth_depth)
    rail_depth = -rear - front
    rail = s3d.extrude("rail", s3d.rect(rail_h, rail_depth, r=0.25), width, both=True)
    rail = s3d.at(rail, ry=90, y=front + rail_depth / 2)
    plate = s3d.join(plate, rail)
    return clamp_holes(plate, bore, hole_pitch, notch, rear)


def back_teeth(ob, width, height, pitch, root, depth):
    profile = s3d.poly(
        [
            (root, -pitch / 2),
            (root - depth, -pitch / 10),
            (root - depth, pitch / 10),
            (root, pitch / 2),
        ]
    )
    tooth = s3d.extrude("tooth", profile, width, both=True, on=s3d.Frame(normal=(1, 0, 0)))
    tooth = s3d.at(
        tooth, on=s3d.grid(1, round(height / pitch), 0, pitch, on=s3d.Frame(normal=(1, 0, 0)))
    )
    return s3d.join(ob, tooth)


def clamp_holes(ob, bore, pitch, notch, rear):
    back = s3d.Frame((0, rear, 0), normal=(0, -1, 0))
    ob = s3d.hole(ob, bore, on=s3d.grid(2, 1, pitch, on=back), csk=(bore + 0.35, 10))
    ob = s3d.hole(ob, notch, on=s3d.grid(1, 2, 0, pitch, on=back), csk=(notch + 0.35, 10))
    return ob
