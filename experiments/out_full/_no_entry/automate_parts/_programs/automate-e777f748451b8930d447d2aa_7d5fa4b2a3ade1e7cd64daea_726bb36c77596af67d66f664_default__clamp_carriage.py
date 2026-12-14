import math

import sand3d as s3d


def clamp_carriage_alone():
    b0 = clamp_carriage_body()
    return s3d.assembly("clamp_carriage_alone", b0)


def clamp_carriage_body():
    return s3d.group(
        "clamp_carriage_body",
        s3d.transform(clamp_carriage("clamp_carriage"), x=0, y=0, z=8.33, rx=0, ry=0, rz=0),
    )


def clamp_carriage(
    name,
    width=69.66,
    depth=50.8,
    height=16.66,
    bore_d=6.1,
    bore_pitch=20.32,
    crown_width=30.48,
    shoulder_z=-3.35,
    flange_bottom=-6.27,
    step_width=55.88,
    step_bottom=-7.82,
    pad_width=38.1,
    pad_depth=30.48,
    corner=2.54,
    mounting_d=2.0,
    mounting_margin=4,
    bore_z=2.34,
):
    crown_x = crown_width / 2
    shoulder_x = crown_x + (height / 2 - shoulder_z) / math.sqrt(3)
    profile = s3d.poly(
        [
            (-width / 2, flange_bottom),
            (width / 2, flange_bottom),
            (width / 2, shoulder_z),
            (shoulder_x, shoulder_z),
            (crown_x, height / 2),
            (-crown_x, height / 2),
            (-shoulder_x, shoulder_z),
            (-width / 2, shoulder_z),
        ]
    )
    body = s3d.extrude(name, profile, depth, both=True, on=s3d.Frame(normal=(0, 1, 0)))
    footprint = s3d.at(
        s3d.extrude("footprint", s3d.rect(width, depth, chamfer=corner), height), z=-height / 2
    )
    body = s3d.intersect(body, footprint)
    step = s3d.at(
        s3d.extrude("step", s3d.rect(step_width, depth), flange_bottom - step_bottom), z=step_bottom
    )
    pad = s3d.at(
        s3d.extrude("pad", s3d.rect(pad_width, pad_depth), step_bottom + height / 2), z=-height / 2
    )
    body = s3d.join(body, step, pad)
    return carriage_holes(
        body, bore_d, bore_pitch, bore_z, depth, width, mounting_d, mounting_margin, shoulder_z
    )


def carriage_holes(body, bore_d, bore_pitch, bore_z, depth, width, mounting_d, margin, flange_top):
    s3d.hole(
        body,
        bore_d,
        on=s3d.grid(2, 1, bore_pitch, on=s3d.Frame((0, -depth / 2, bore_z), normal=(0, 1, 0))),
    )
    s3d.hole(
        body,
        mounting_d,
        on=s3d.grid(2, 2, width - 2 * margin, depth - 2 * margin).move(z=flange_top),
    )
    return body
