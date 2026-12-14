import math

import sand3d as s3d


def flanged_bearing_spacer_alone():
    b0 = flanged_bearing_spacer_body()
    return s3d.assembly("flanged_bearing_spacer_alone", b0)


def flanged_bearing_spacer_body():
    return s3d.group(
        "flanged_bearing_spacer_body",
        s3d.transform(
            flanged_bearing_spacer("flanged_bearing_spacer"), x=0, y=0, z=5, rx=0, ry=0, rz=0
        ),
    )


def flanged_bearing_spacer(name):
    profile = [
        (9.1, -5),
        (15.1, -5),
        (13.1, -3),
        (13.1, 3),
        (15.1, 5),
        (11.1, 5),
        (11.1, -3.5),
        (9.1, -3.5),
    ]
    return s3d.revolve(name, profile)
