import math

import sand3d as s3d


def deep_lid_alone():
    b0 = deep_lid_body()
    return s3d.assembly("deep_lid_alone", b0)


def deep_lid_body():
    return s3d.group(
        "deep_lid_body",
        s3d.transform(deep_lid("deep_lid"), x=0, y=0, z=6.55, rx=0, ry=0, rz=0),
    )


def deep_lid(
    name,
    d=26.8,
    h=13.1,
    bore_d=15.9,
    pitch=5.25,
    foot_d=22,
    neck_d=22.2,
    thread_d=23.6,
    groove_d=23.8,
    foot_h=1.5,
    thread_h=2.4,
    neck_h=0.8,
    groove_h=2.5,
    flange_h=3,
    bevel=0.4,
):
    bottom = -h / 2
    foot_top = bottom + foot_h
    belt_bottom = foot_top + bevel
    belt_top = belt_bottom + thread_h
    flange_bottom = belt_top + neck_h
    groove_bottom = flange_bottom + flange_h
    groove_top = groove_bottom + groove_h
    r = d / 2
    root = neck_d / 2
    crest = thread_d / 2
    tooth_pitch = thread_h / 3
    outline = [
        (0, bottom),
        (foot_d / 2, bottom),
        (foot_d / 2, foot_top),
        ((thread_d - 2 * bevel) / 2, foot_top),
        (crest, belt_bottom),
    ]
    for i in range(3):
        z = belt_bottom + i * tooth_pitch
        outline.extend([(root, z + tooth_pitch / 2), (crest, z + tooth_pitch)])
    outline.extend(
        [
            (root, belt_top),
            (root, flange_bottom),
            (r, flange_bottom),
            (r, groove_bottom),
            (groove_d / 2, groove_bottom),
            (groove_d / 2, groove_top),
            (r, groove_top),
            (r, h / 2),
            (0, h / 2),
        ]
    )
    lid = s3d.revolve(name, outline)
    return bore(lid, bore_d)


def bore(ob, diameter):
    return s3d.hole(ob, diameter)
