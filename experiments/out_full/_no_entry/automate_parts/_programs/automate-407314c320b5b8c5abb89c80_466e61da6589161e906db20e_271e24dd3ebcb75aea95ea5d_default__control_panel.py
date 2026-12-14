import math

import sand3d as s3d


def control_panel_alone():
    b0 = control_panel_body()
    return s3d.assembly("control_panel_alone", b0)


def control_panel_body():
    return s3d.group(
        "control_panel_body",
        s3d.transform(control_panel("control_panel"), x=0, y=0, z=1.5, rx=0, ry=0, rz=0),
    )


def control_panel(
    name,
    w=149.67,
    d=70.38,
    t=3,
    hole_d=5.5,
    large_d=50,
    pitch=45,
    end_y=24.5,
    shoulder=28,
    bevel=8,
    vent_w=18,
    vent_pitch=2,
):
    outline = s3d.poly(
        [
            (-w / 2, -end_y),
            (-shoulder, -d / 2),
            (shoulder, -d / 2),
            (w / 2, -end_y),
            (w / 2, end_y),
            (shoulder, d / 2),
            (-shoulder, d / 2),
            (-w / 2, end_y),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = edge_slopes(plate, w, d, t, bevel)
    top = s3d.Frame((0, 0, t / 2))
    s3d.hole(plate, large_d, on=s3d.grid(2, 1, 2 * pitch).move(y=-0.41))
    s3d.hole(
        plate, hole_d, on=s3d.grid(2, 2, pitch, pitch, on=top).move(y=-0.41), cbore=(hole_d, 1.9)
    )
    s3d.hole(plate, 5, csk=(13, 106.26), on=s3d.ring(4, 9.37, on=top).move(y=12.34))
    s3d.hole(plate, 6, csk=(20, 133.6), on=s3d.grid(2, 1, 21, on=top).move(y=-12.69))
    s3d.pocket(plate, s3d.rect(17, 26, r=4), on=top.move(y=12.34))
    s3d.hole(plate, 3, on=s3d.grid(2, 2, w - 10, pitch, on=top).move(y=-0.41))
    s3d.pocket(
        plate,
        s3d.rect(vent_w, 0.5),
        on=s3d.grid(1, 3, 0, vent_pitch, on=top).move(y=d / 2 - vent_pitch),
    )
    return plate


def edge_slopes(ob, w, d, t, bevel):
    tool = s3d.extrude(
        "edge slope",
        s3d.poly([(d / 2 - bevel, t / 2), (d / 2, t / 2), (d / 2, -t / 2)]),
        w + 2,
        both=True,
    )
    tool = s3d.at(tool, rx=90, rz=90)
    opposite = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(ob, tool, opposite)
