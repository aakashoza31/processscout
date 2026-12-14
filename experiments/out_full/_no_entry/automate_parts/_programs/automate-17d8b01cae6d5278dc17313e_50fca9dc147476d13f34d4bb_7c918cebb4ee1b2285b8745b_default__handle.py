import math

import sand3d as s3d


def handle_alone():
    b0 = handle_body()
    return s3d.assembly("handle_alone", b0)


def handle_body():
    return s3d.group(
        "handle_body",
        s3d.transform(handle("handle"), x=0, y=0, z=9.53, rx=0, ry=0, rz=0),
    )


def handle(
    name,
    width=24.69,
    length=55.81,
    height=19.05,
    outer=24.13,
    bore=19.05,
    hub_x=-0.28,
    hub_y=-15.84,
    wall=2.54,
    lean=6,
    shoulder_y=-1,
    tip_top=-1.1,
    top_drop=0.51,
):
    hub = s3d.extrude(name, s3d.circle(outer), height, both=True)
    s3d.hole(hub, bore)
    hub = s3d.at(hub, x=hub_x, y=hub_y)
    lever = lever_plate(
        "lever", length / 2 - hub_y, height, wall, shoulder_y - hub_y, tip_top, top_drop
    )
    lever = s3d.at(lever, rx=90, rz=90 + lean, x=width / 2 - wall / 2, y=hub_y)
    return s3d.join(hub, lever)


def lever_plate(name, reach, height, wall, shoulder, tip_top, top_drop):
    outline = s3d.poly(
        [
            (0, -height / 2),
            (reach, -height / 2),
            (reach, tip_top),
            (shoulder, height / 2 - top_drop),
            (0, height / 2 - top_drop),
        ]
    )
    return s3d.extrude(name, outline, wall, both=True)
