import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=4.24, rx=0, ry=0, rz=0),
    )


def operating_lever(
    name,
    length=77.39,
    width=15,
    height=8.48,
    thickness=2.5,
    nose_d=10,
    pin_d=2,
    fork_gap=12,
    bend_x=-30.7,
    slope=5,
    slot_end=-32.9,
):
    left = -length / 2
    right = length / 2
    peak = height / 2
    end_z = peak - (right - bend_x) * math.tan(math.radians(slope))
    side = s3d.poly(
        [
            (left, -1.7),
            (bend_x, peak),
            (right, end_z),
            (right, end_z - thickness),
            (bend_x, peak - thickness),
            (left, -1.7 - thickness),
        ]
    )
    lever = s3d.at(s3d.extrude(name, side, width, both=True), rx=90)
    plan = s3d.poly(
        [
            (left, -width / 2),
            (bend_x, -width / 2),
            (right - nose_d / 2, -nose_d / 2),
            s3d.arc(center=(right - nose_d / 2, 0), r=nose_d / 2, start=270, end=450),
            (bend_x, width / 2),
            (left, width / 2),
        ]
    )
    lever = s3d.intersect(lever, s3d.extrude("plan", plan, height * 2, both=True))
    lever = fork_opening(lever, left, slot_end, fork_gap, height)
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), width, both=True), rx=90, x=-37.02, z=-2.67)
    return s3d.join(lever, pin)


def fork_opening(ob, left, end, gap, height):
    cutter = s3d.at(
        s3d.extrude("fork slot", s3d.rect((end - left) * 2, gap), height * 2, both=True), x=left
    )
    return s3d.cut(ob, cutter)
