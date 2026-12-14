import math

import sand3d as s3d


def barrel_alone():
    b0 = barrel_body()
    return s3d.assembly("barrel_alone", b0)


def barrel_body():
    return s3d.group(
        "barrel_body",
        s3d.transform(barrel("barrel"), x=0, y=0, z=186.11, rx=0, ry=0, rz=0),
    )


def barrel(
    name,
    diameter=60,
    body_length=75,
    centre_y=147.61,
    bore=14,
    pitch_radius=20,
    counterbore=18.78,
    counter_depth=10,
    pin_d=7.5,
    total_length=94.3,
    relief=2,
    relief_width=3.5,
    axle_centre=148,
    band_length=25,
    taper_length=22.4,
    neck_length=3,
):
    rear = centre_y - body_length / 2
    shoulder = rear + counter_depth
    front = centre_y + body_length / 2
    groove = shoulder + band_length
    edge_break = relief / 2
    profile = [
        (0, shoulder),
        (diameter / 2 - edge_break, shoulder),
        (diameter / 2, shoulder + edge_break),
        (diameter / 2, groove),
        (diameter / 2 - relief, groove),
        (diameter / 2 - relief, groove + relief_width),
        (diameter / 2, groove + relief_width),
        (diameter / 2, front - edge_break),
        (diameter / 2 - edge_break, front),
        (0, front),
    ]
    body = s3d.at(s3d.revolve(name, s3d.poly(profile)), rx=-90)
    tail = s3d.at(
        s3d.cone(
            "rear_taper", diameter - counter_depth * 2, counter_depth, d2=diameter - counter_depth
        ),
        rx=-90,
        y=rear,
    )
    body = s3d.join(body, tail)
    body = drill_barrel(
        body,
        bore,
        pitch_radius,
        rear,
        counterbore,
        counter_depth,
        taper_length,
        body_length,
        neck_length,
    )
    pin = s3d.at(
        s3d.extrude("axle", s3d.circle(pin_d), total_length, both=True), rx=90, y=axle_centre
    )
    return s3d.join(body, pin)


def drill_barrel(body, bore, radius, rear, counterbore, depth, taper_length, length, neck):
    back = s3d.Frame((0, rear, 0), normal=(0, -1, 0))
    frames = s3d.ring(6, radius, start=90, on=back)
    body = s3d.hole(body, bore - 1, on=frames)
    body = s3d.hole(body, bore, depth=length - neck, on=frames)
    body = s3d.hole(body, counterbore, depth=depth, on=frames)
    taper_frame = s3d.Frame((0, rear + depth, 0), normal=(0, -1, 0))
    body = s3d.hole(
        body, bore + 1, depth=taper_length, on=s3d.ring(6, radius, start=90, on=taper_frame)
    )
    return body
