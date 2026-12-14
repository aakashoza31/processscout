import math

import sand3d as s3d


def sear_alone():
    b0 = sear_body()
    return s3d.assembly("sear_alone", b0)


def sear_body():
    return s3d.group(
        "sear_body",
        s3d.transform(sear("sear"), x=0, y=0, z=8.5, rx=0, ry=0, rz=0),
    )


def sear(
    name,
    w=14,
    length=42,
    height=17,
    web=5.8,
    web_height=10,
    foot_length=6,
    foot_y=-15,
    fork_y=15,
    radius=6,
    slot_d=6.8,
    slot_y=17.6,
    lug_width=4,
    lug_start=9.2,
    pin_d=3.6,
    pin_y=16,
    pin_z=0.3,
    bore_d=3,
    bore_y=7,
    bore_z=4.5,
    toe_drop=3.2,
):
    low = height / 2 - web_height
    outline = s3d.poly(
        [
            (-web / 2, -length / 2),
            (web / 2, -length / 2),
            (web / 2, fork_y - (w - web) / 2),
            (w / 2, fork_y),
            (w / 2, length / 2),
            (-w / 2, length / 2),
            (-w / 2, fork_y),
            (-web / 2, fork_y - (w - web) / 2),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, web_height), z=low)
    body = round_fork(body, w, length, height, fork_y, radius, low)
    foot = s3d.at(s3d.box("heel", web, foot_length, height - web_height), y=foot_y, z=-height / 2)
    lug_end = slot_y - slot_d / 2
    toe = s3d.at(
        s3d.box("toe", lug_width, lug_end - lug_start, toe_drop),
        y=(lug_start + lug_end) / 2,
        z=low - toe_drop,
    )
    body = s3d.join(body, foot, toe)
    body = fork_slot(body, slot_d, slot_y, length, height)
    s3d.hole(body, bore_d, on=s3d.Frame((w / 2, bore_y, bore_z), normal=(1, 0, 0)))
    s3d.hole(body, pin_d, on=s3d.Frame((w / 2, pin_y, pin_z), normal=(1, 0, 0)))
    return body


def round_fork(body, w, length, height, fork_y, radius, low):
    side = s3d.poly(
        [
            (-length / 2, low),
            (length / 2, low),
            (length / 2, height / 2 - radius),
            s3d.arc(center=(fork_y, height / 2 - radius), r=radius, start=0, end=90),
            (-length / 2, height / 2),
        ]
    )
    tool = s3d.extrude("side envelope", side, w, both=True)
    tool = s3d.at(tool, rx=90, rz=90)
    return s3d.intersect(body, tool)


def fork_slot(body, d, y, length, height):
    profile = s3d.poly(
        [
            (-d / 2, length),
            (-d / 2, y),
            s3d.arc(center=(0, y), r=d / 2, start=180, end=360),
            (d / 2, length),
        ]
    )
    return s3d.pocket(body, profile, depth=height, on=s3d.Frame((0, 0, height / 2)))
