import math

import sand3d as s3d


def chain_link_alone():
    b0 = chain_link_body()
    return s3d.assembly("chain_link_alone", b0)


def chain_link_body():
    return s3d.group(
        "chain_link_body",
        s3d.transform(chain_link("chain_link"), x=0, y=0, z=7.15, rx=0, ry=0, rz=0),
    )


def chain_link(
    name,
    w=26.65,
    length=30.4,
    h=14.3,
    inner_t=2.3,
    outer_t=2.4,
    left_x=-6.47,
    right_x=9.43,
    axis_z=0.3,
    end_d=13.7,
    bore_d=14.79,
    step_x=-2.47,
    floor_x=4.03,
    floor_z=-4.75,
    inner_y=11.15,
    gap=0.5,
):
    bottom = -h / 2
    top = h / 2
    outer_y = length / 2 - outer_t / 2
    inner_profile = s3d.poly(
        [
            (left_x, top),
            (right_x, top),
            (right_x, floor_z),
            (floor_x, floor_z),
            (floor_x, bottom),
            (step_x, bottom),
            s3d.arc(center=(left_x, axis_z), r=end_d / 2, start=250, end=90),
        ]
    )
    inner = s3d.at(s3d.extrude("inner", inner_profile, inner_t, both=True), rx=90, y=inner_y)
    inner = pivot_recesses(inner, right_x, left_x, axis_z, bore_d, inner_y + inner_t / 2)
    bridge_profile = s3d.poly(
        [
            (step_x, bottom),
            (floor_x, bottom),
            (floor_x, floor_z),
            (right_x, floor_z),
            (right_x, top),
            (step_x, top),
        ]
    )
    bridge = s3d.at(
        s3d.extrude("step", bridge_profile, gap + gap / 10, both=True),
        rx=90,
        y=inner_y + inner_t / 2 + gap / 2,
    )
    bridge = s3d.hole(bridge, bore_d, on=s3d.Frame((right_x, 0, axis_z), normal=(0, 1, 0)))
    pin_d = w / 2 - right_x
    outer_profile = s3d.poly(
        [
            (step_x, bottom),
            (w / 2, bottom),
            (w / 2, axis_z),
            s3d.arc(center=(right_x, axis_z), r=pin_d, start=0, end=40),
            (right_x, top),
            (step_x, top),
        ]
    )
    outer = s3d.at(s3d.extrude(name, outer_profile, outer_t, both=True), rx=90, y=outer_y)
    pin = s3d.at(s3d.cone("pin", 5.2, 1.4 + gap / 10, d2=5.8), rx=-90, x=right_x, y=11.4, z=axis_z)
    half = s3d.join(outer, inner, bridge, pin)
    other = s3d.transform(s3d.copy(half), mirror="y")
    upper_w = 3.18
    upper_t = 1.9
    upper = s3d.at(
        s3d.extrude("upper", s3d.rect(upper_w, 2 * inner_y), upper_t),
        x=-0.05 + upper_w / 2,
        z=top - upper_t,
    )
    lower = s3d.at(
        s3d.extrude("lower", s3d.rect(floor_x - step_x, 2 * inner_y), outer_t),
        x=(step_x + floor_x) / 2,
        z=bottom,
    )
    return s3d.join(half, other, upper, lower)


def pivot_recesses(ob, right_x, left_x, z, d, outer_y):
    ob = s3d.hole(ob, d, on=s3d.Frame((right_x, 0, z), normal=(0, 1, 0)))
    return s3d.hole(
        ob, 5.42, depth=1.35, csk=(6.14, 30), on=s3d.Frame((left_x, outer_y, z), normal=(0, 1, 0))
    )
