import math

import sand3d as s3d


def cabinet_door_alone():
    b0 = cabinet_door_body()
    return s3d.assembly("cabinet_door_alone", b0)


def cabinet_door_body():
    return s3d.group(
        "cabinet_door_body",
        s3d.transform(cabinet_door("cabinet_door"), x=0, y=0, z=38.1, rx=0, ry=0, rz=0),
    )


def cabinet_door(name, width=19.05, length=127, height=76.2):
    radius = width
    half_width = width / 2
    half_height = height / 2
    section = s3d.poly(
        [
            (-half_width, -half_height + radius),
            (-half_width, half_height),
            s3d.arc(center=(-half_width, half_height - radius), r=radius, start=90, end=0),
            (half_width, -half_height),
            s3d.arc(center=(half_width, -half_height + radius), r=radius, start=270, end=180),
        ]
    )
    ob = s3d.extrude(name, section, length, both=True)
    return s3d.at(ob, rx=90)
