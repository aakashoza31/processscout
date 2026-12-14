import math

import sand3d as s3d


def mounting_base_alone():
    b0 = mounting_base_body()
    return s3d.assembly("mounting_base_alone", b0)


def mounting_base_body():
    return s3d.group(
        "mounting_base_body",
        s3d.transform(mounting_base("mounting_base"), x=0, y=0, z=9, rx=0, ry=0, rz=0),
    )


def mounting_base(
    name,
    w=110,
    d=40,
    h=18,
    lug_d=9,
    lug_length=10,
    bore_d=3.3,
    middle_x=25,
    groove_a=2.4,
    groove_b=3.2,
    mount_d=7,
    first_groove=6.8,
    second_groove=13.4,
    rear_step=1,
):
    rear = -d / 2 + lug_d
    profile = s3d.poly(
        [
            (-d / 2, -h / 2),
            (d / 2, -h / 2),
            (d / 2, 0),
            (second_groove + groove_b, 0),
            (second_groove + groove_b, -groove_b),
            (second_groove, -groove_b),
            (second_groove, 0),
            (first_groove + groove_a, 0),
            (first_groove + groove_a, -groove_a),
            (first_groove, -groove_a),
            (first_groove, 0),
            (rear, 0),
            (rear, -rear_step),
            (-d / 2, -rear_step),
        ]
    )
    base = s3d.extrude(name, profile, w, on=s3d.Frame((-w / 2, 0, 0), normal=(1, 0, 0)))
    end_frames = s3d.grid(2, 1, w - lug_length)
    ear = hinge_ear(lug_d, lug_length, rear_step)
    ears = s3d.at(ear, on=end_frames, y=-d / 2 + lug_d / 2, z=lug_d / 2)
    s3d.join(base, ears)
    middle = s3d.at(
        hinge_ear(lug_d, lug_length, rear_step), x=middle_x, y=-d / 2 + lug_d / 2, z=lug_d / 2
    )
    s3d.join(base, middle)
    drill_ears(base, w, lug_d, bore_d, -d / 2 + lug_d / 2)
    s3d.hole(
        base,
        mount_d,
        on=s3d.Frame((w / 2 - lug_length - mount_d / 2 + rear_step, -rear_step, 0)),
        depth=h / 3,
    )
    return base


def hinge_ear(d, length, step):
    cap = s3d.extrude("ear", s3d.circle(d), length, both=True)
    s3d.at(cap, ry=90)
    foot = s3d.extrude("ear_foot", s3d.rect(length, d), d / 2 + step)
    s3d.at(foot, z=-d / 2 - step)
    return s3d.join(cap, foot)


def drill_ears(base, w, d, bore, y):
    s3d.hole(base, bore, on=s3d.Frame((w / 2, y, d / 2), normal=(1, 0, 0)), depth=w)
