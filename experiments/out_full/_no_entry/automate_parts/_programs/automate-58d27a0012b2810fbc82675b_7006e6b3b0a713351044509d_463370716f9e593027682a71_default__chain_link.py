import math

import sand3d as s3d


def chain_link_alone():
    b0 = chain_link_body()
    return s3d.assembly("chain_link_alone", b0)


def chain_link_body():
    return s3d.group(
        "chain_link_body",
        s3d.transform(chain_link("chain_link"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def chain_link(
    name,
    w=15,
    length=23.75,
    thick=8,
    wall=1,
    cheek=1.6,
    gap=0.4,
    pin_d=4.5,
    bore_d=4.7,
    span=17.5,
    inner_r=1.4,
    clearance_d=8.8,
    rib_length=3.5,
):
    nose = length / 2 - thick / 2
    rear = nose - span
    inner_w = w - 2 * (cheek + gap)
    body = s3d.extrude(name, s3d.rect(inner_w, thick, r=gap), span, both=True)
    tunnel = s3d.extrude(
        "tunnel", s3d.rect(inner_w - 2 * wall, thick - 2 * wall, r=inner_r), length, both=True
    )
    s3d.cut(body, tunnel)
    s3d.at(body, rx=90, y=(nose + rear) / 2)
    trim_bridge(body, w, rear, thick, wall)
    s3d.hole(body, bore_d, on=s3d.Frame((-w / 2, nose, 0), normal=(-1, 0, 0)))
    side = cheek_plate("cheek", cheek, thick, rear, nose, bore_d, clearance_d, wall, gap)
    s3d.at(side, x=w / 2 - cheek / 2)
    twin = s3d.transform(s3d.copy(side), mirror="x")
    pin_length = (w - inner_w) / 2 + wall
    pin = s3d.extrude("pin", s3d.circle(pin_d), pin_length, both=True)
    s3d.at(pin, ry=90, x=w / 2 - pin_length / 2, y=rear)
    pin_twin = s3d.transform(s3d.copy(pin), mirror="x")
    rib = s3d.extrude("attachment rib", s3d.rect(gap + wall, rib_length), thick, both=True)
    s3d.at(rib, x=inner_w / 2 + gap / 2, y=rear + thick - rib_length / 2)
    rib_twin = s3d.transform(s3d.copy(rib), mirror="x")
    s3d.join(body, side, twin, pin, pin_twin, rib, rib_twin)
    return body


def trim_bridge(body, w, rear, h, wall):
    ramp = s3d.poly(
        [
            (rear - wall, h / 2 + wall),
            (rear + h / 2, h / 2 + wall),
            (rear + h / 2 - wall, h / 2),
            (rear + h / 2 - 2 * wall, h / 2 - wall),
            (rear - wall, h / 2 - wall),
        ]
    )
    cutter = s3d.extrude("rear ramp", ramp, w, both=True)
    s3d.at(cutter, rx=90, rz=90)
    return s3d.cut(body, cutter)


def cheek_plate(name, t, h, rear, nose, bore_d, clearance_d, wall, gap):
    outline = s3d.poly(
        [
            (rear, -h / 2),
            (nose, -h / 2),
            s3d.arc(center=(nose, 0), r=h / 2, start=-90, end=90),
            (rear + h / 2 - wall + gap, h / 2),
            (rear, 0),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, bore_d, on=(nose, 0))
    s3d.hole(plate, clearance_d, on=(rear, 0))
    return s3d.at(plate, rx=90, rz=90)
