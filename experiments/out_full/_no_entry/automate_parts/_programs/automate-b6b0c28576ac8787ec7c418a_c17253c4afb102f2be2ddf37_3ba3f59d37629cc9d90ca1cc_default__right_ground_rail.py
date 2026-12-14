import math

import sand3d as s3d


def right_ground_rail_alone():
    b0 = right_ground_rail_body()
    return s3d.assembly("right_ground_rail_alone", b0)


def right_ground_rail_body():
    return s3d.group(
        "right_ground_rail_body",
        s3d.transform(right_ground_rail("right_ground_rail"), x=0, y=0, z=50.8, rx=0, ry=0, rz=0),
    )


def right_ground_rail(name, w=76.2, length=2133.6, height=101.6):
    t = height * (4.76 / 101.6)
    rail = s3d.at(s3d.extrude(name, s3d.rect(w, length), t, both=True), z=height / 2 - t / 2)
    post_len = height * (96.84 / 101.6)
    post = s3d.at(
        s3d.tube(name + "_shaft", 48.26, 40.89, post_len), y=length / 2 - 38.1, z=-height / 2
    )
    s3d.join(rail, post)
    return rail
