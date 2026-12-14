import math

import sand3d as s3d


def actuator_beam_alone():
    b0 = actuator_beam_body()
    return s3d.assembly("actuator_beam_alone", b0)


def actuator_beam_body():
    return s3d.group(
        "actuator_beam_body",
        s3d.transform(actuator_beam("actuator_beam"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def actuator_beam(
    name,
    length=100,
    width=35,
    height=20,
    web=4.5,
    flange=3,
    window_width=20,
    window_height=12,
    rib_width=16,
    shaft_d=4,
    shaft_length=15,
    shaft_inset=6,
):
    depth = width - shaft_length
    beam = s3d.at(
        s3d.extrude(name, s3d.rect(length, depth), height, both=True), y=-shaft_length / 2
    )
    beam = channel_reliefs(beam, length, depth, height, web, flange, window_width, rib_width)
    beam = centre_window(beam, window_width, window_height, depth)
    pin = s3d.at(
        s3d.cylinder("shaft", shaft_d, shaft_length),
        x=length / 2 - shaft_inset,
        y=width / 2 - shaft_length,
        rx=-90,
    )
    return s3d.join(beam, pin)


def channel_reliefs(beam, length, depth, height, web, flange, window_width, rib_width):
    relief_length = (length - window_width) / 2 - rib_width
    pitch = length - relief_length
    frames = s3d.grid(2, px=pitch, on=s3d.bbox(beam, "-Y"))
    return s3d.pocket(
        beam, s3d.rect(relief_length, height - 2 * flange), depth=depth - web, on=frames
    )


def centre_window(beam, width, height, depth):
    return s3d.pocket(beam, s3d.rect(width, height), depth=depth, on=s3d.bbox(beam, "-Y"))
