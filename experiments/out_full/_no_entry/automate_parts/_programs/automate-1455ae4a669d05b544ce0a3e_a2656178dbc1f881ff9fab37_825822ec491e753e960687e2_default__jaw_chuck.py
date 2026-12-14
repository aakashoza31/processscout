import math

import sand3d as s3d


def jaw_chuck_alone():
    b0 = jaw_chuck_body()
    return s3d.assembly("jaw_chuck_alone", b0)


def jaw_chuck_body():
    return s3d.group(
        "jaw_chuck_body",
        s3d.transform(jaw_chuck("jaw_chuck"), x=0, y=0, z=60.02, rx=0, ry=0, rz=0),
    )


def jaw_chuck(
    name,
    diameter=120,
    rear_d=107,
    rear_x=-45.1,
    front_x=14.9,
    jaw_width=20,
    jaw_height=59,
    step=10,
    rise=17,
    bore_d=10,
    bore_pitch=48,
    bore_depth=25,
):
    radius = diameter / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, rear_x),
                (rear_d / 2 - 2, rear_x),
                (rear_d / 2, rear_x + 2),
                (rear_d / 2, rear_x + 5),
                (radius - 2, rear_x + 5),
                (radius, rear_x + 7),
                (radius, front_x - 5),
                (radius - 5, front_x),
                (0, front_x),
            ]
        ),
    )
    jaws = stepped_jaws(name + "_jaws", front_x, jaw_width, jaw_height, step, rise)
    s3d.join(body, jaws)
    rear_holes(body, bore_d, bore_pitch, bore_depth, rear_x)
    return s3d.transform(body, ry=90)


def stepped_jaws(name, front, width, height, step, rise):
    profile = s3d.poly(
        [
            (0, front),
            (0, front + 3 * step),
            (-(height - 2 * rise), front + 3 * step),
            (-(height - 2 * rise), front + 2 * step),
            (-(height - rise), front + 2 * step),
            (-(height - rise), front + step),
            (-height, front + step),
            (-height, front),
        ]
    )
    jaw = s3d.extrude(name, profile, width, both=True)
    return s3d.at(jaw, on=s3d.ring(3, 0).turn(rx=90))


def rear_holes(body, d, pitch, depth, x):
    return s3d.hole(
        body,
        d,
        depth=depth,
        on=s3d.ring(4, pitch, start=45, on=s3d.Frame(origin=(0, 0, x), normal=(0, 0, -1))),
    )
