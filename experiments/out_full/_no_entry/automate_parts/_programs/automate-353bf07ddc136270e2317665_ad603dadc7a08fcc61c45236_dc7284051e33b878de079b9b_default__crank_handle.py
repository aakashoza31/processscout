import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=18.86, rx=0, ry=0, rz=0),
    )


def crank_handle(
    name, thickness=7.89, reach=43.18, height=37.73, bore_d=2.54, knob_d=17.81, tip_d=6.35
):
    knob = (reach / 2 - knob_d / 2, height / 2 - knob_d / 2)
    tip = (-17.82, -15.0)
    outline = handle_outline(knob, knob_d / 2, tip, tip_d / 2)
    body = s3d.extrude(name, outline, thickness, both=True)
    body = handle_bore(body, bore_d, tip)
    return s3d.at(body, rx=90, rz=90)


def handle_outline(knob, radius, tip, tip_radius):
    return s3d.poly(
        [
            (-2.0, 2.7),
            s3d.arc(center=knob, r=radius, start=150, end=-70),
            (2.7, -2.7),
            s3d.arc(center=tip, r=tip_radius, start=-50, end=-230),
        ]
    )


def handle_bore(body, diameter, centre):
    return s3d.hole(body, diameter, on=centre)
