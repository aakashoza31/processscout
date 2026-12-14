import math

import sand3d as s3d


def cable_carrier_bracket_alone():
    b0 = cable_carrier_bracket_body()
    return s3d.assembly("cable_carrier_bracket_alone", b0)


def cable_carrier_bracket_body():
    return s3d.group(
        "cable_carrier_bracket_body",
        s3d.transform(
            cable_carrier_bracket("cable_carrier_bracket"), x=0, y=0, z=20, rx=0, ry=0, rz=0
        ),
    )


def cable_carrier_bracket(
    name, w=71.1, depth=20, h=40, t=5, hole_d=5.5, pitch=10, end_margin=8.6, hole_height=9.75
):
    wall_y = depth / 2 - t / 2
    web = s3d.at(s3d.extrude(name, s3d.rect(w, h), t, both=True), rx=90, y=wall_y)
    flange = s3d.at(s3d.extrude("return", s3d.rect(t, depth), h, both=True), x=w / 2 - t / 2)
    foot = triangular_foot(w, depth, t, h)
    web = s3d.join(web, flange, foot)
    first_end = -w / 2 + end_margin
    bore_frame = s3d.Frame(
        (first_end + pitch / 2, depth / 2, hole_height), normal=(0, 1, 0), up=(0, 0, 1)
    )
    web = wall_bores(web, hole_d, t, pitch, bore_frame)
    slot_frame = s3d.Frame((first_end + pitch / 2, depth / 2, 0), normal=(0, 1, 0), up=(0, 0, 1))
    web = wall_slots(web, hole_d, t, pitch, slot_frame)
    end_frame = s3d.Frame((w / 2, 0, 0), normal=(-1, 0, 0), up=(0, 0, 1))
    web = s3d.hole(web, hole_d, depth=t, on=s3d.grid(1, 2, 0, h / 2, on=end_frame))
    return web


def triangular_foot(w, depth, t, h):
    outline = s3d.poly(
        [(-w / 2, depth / 2 - t), (w / 2 - t, -depth / 2), (w / 2 - t, depth / 2 - t)]
    )
    return s3d.at(s3d.extrude("foot", outline, t), z=-h / 2)


def wall_bores(ob, d, t, pitch, frame):
    return s3d.hole(ob, d, depth=t, on=s3d.grid(3, 1, pitch, on=frame.move(x=-pitch)))


def wall_slots(ob, d, t, pitch, frame):
    return s3d.pocket(
        ob, s3d.slot(pitch + d, d), depth=t, on=s3d.grid(2, 1, 2 * pitch, on=frame.move(x=-pitch))
    )
