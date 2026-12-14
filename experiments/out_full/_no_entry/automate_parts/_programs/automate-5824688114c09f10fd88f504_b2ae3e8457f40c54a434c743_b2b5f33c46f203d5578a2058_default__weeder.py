import math

import sand3d as s3d


def weeder_alone():
    b0 = weeder_body()
    return s3d.assembly("weeder_alone", b0)


def weeder_body():
    return s3d.group(
        "weeder_body",
        s3d.transform(weeder("weeder"), x=0, y=0, z=27.68, rx=0, ry=0, rz=0),
    )


def weeder(
    name,
    d=70,
    h=15,
    spike_length=40,
    hole_d=3.5,
    outer_radius=27.5,
    bolt_radius=17.5,
    inner_radius=12.5,
    pin_d=8.5,
    pin_neck=4.54,
    pin_pitch=10,
):
    top = (h + spike_length) / 2
    bottom = top - h
    plate = s3d.at(s3d.cylinder(name, d, h), z=bottom)
    s3d.chamfer(plate, 1.5, d2=2.5, edges="top")
    drill_patterns(plate, h, top, hole_d, outer_radius, bolt_radius, inner_radius)
    pin = make_pin(pin_d, pin_neck, spike_length)
    pins = s3d.at(
        pin, on=s3d.grid(1, 2, py=pin_pitch).move(y=-pin_pitch / 2, z=bottom - spike_length)
    )
    return s3d.merge(plate, pins)


def drill_patterns(plate, h, top, hole_d, outer_radius, bolt_radius, inner_radius):
    s3d.hole(plate, hole_d, depth=h, on=s3d.ring(12, outer_radius, start=15).move(z=top))
    s3d.hole(plate, 5.5, depth=h, on=s3d.ring(3, inner_radius, start=90).move(z=top))
    s3d.hole(
        plate, 5, depth=h, on=s3d.ring(3, bolt_radius, start=30).move(z=top), cbore=(8.5, 1.54)
    )


def make_pin(d, neck, length):
    neck_length = 26.4
    return s3d.revolve(
        "pin",
        s3d.poly(
            [(0, 0), (0.5, 0), (neck / 2, length - neck_length), (d / 2, length), (0, length)]
        ),
    )
