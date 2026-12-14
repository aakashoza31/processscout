import math

import sand3d as s3d


def connector_housing_alone():
    b0 = connector_housing_body()
    return s3d.assembly("connector_housing_alone", b0)


def connector_housing_body():
    return s3d.group(
        "connector_housing_body",
        s3d.transform(connector_housing("connector_housing"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def connector_housing(
    name,
    w=15.1,
    d=16.2,
    h=8,
    wall=0.3,
    lip=1,
    back=5,
    tongue_w=11.6,
    tongue_t=1.27,
    tongue_top=2.3,
    floor=-2.72,
    pin_length=2.2,
    pin_width=0.6,
    pin_pitch=2,
):
    end = d / 2 - pin_length
    front = -d / 2
    rear_cavity = end - back
    top = h / 2 - lip
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w - 2 * lip, end - front), top + h / 2),
        y=(end + front) / 2,
        z=-h / 2,
    )
    body = s3d.join(body, mouth_flare(w, lip, front, floor, top))
    body = open_socket(body, w - 2 * lip - 2 * wall, front, rear_cavity, floor + wall, top - wall)
    body = s3d.pocket(
        body,
        s3d.rect(w, rear_cavity - front + 0.5),
        depth=h / 2 + floor,
        on=s3d.Frame((0, (front + rear_cavity + 0.5) / 2, -h / 2), (0, 0, -1)),
    )
    tongue = s3d.at(
        s3d.extrude("tongue", s3d.rect(tongue_w, rear_cavity - front), tongue_t),
        y=(front + rear_cavity) / 2,
        z=tongue_top - tongue_t,
    )
    body = s3d.join(body, tongue)
    tabs = s3d.extrude("contacts", s3d.rect(pin_width, pin_length), wall)
    tabs = s3d.at(
        tabs, on=s3d.grid(2, 1, pin_pitch), y=end + pin_length / 2, z=tongue_top - tongue_t
    )
    return s3d.join(body, tabs)


def mouth_flare(width, lip, front, floor, top):
    flare = s3d.extrude("mouth", s3d.rect(width, top - floor + 2 * lip), lip, taper=45)
    return s3d.at(flare, rx=-90, y=front, z=(top + floor) / 2)


def open_socket(body, width, front, back, bottom, top):
    return s3d.pocket(
        body,
        s3d.rect(width, top - bottom),
        depth=back - front,
        on=s3d.Frame((0, front, (top + bottom) / 2), (0, -1, 0)),
    )
