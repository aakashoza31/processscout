import math

import sand3d as s3d


def crank_handle_alone():
    b0 = crank_handle_body()
    return s3d.assembly("crank_handle_alone", b0)


def crank_handle_body():
    return s3d.group(
        "crank_handle_body",
        s3d.transform(crank_handle("crank_handle"), x=0, y=0, z=13.5, rx=0, ry=0, rz=0),
    )


def crank_handle(
    name,
    width=40.29,
    depth=19.55,
    height=27,
    strap_t=3,
    end_d=10,
    bore_d=4,
    nose_d=7.37,
    stem_d=3.89,
    stem_h=8,
    ball_d=9.52,
):
    pitch = width - end_d
    mount_z = -height / 2 + end_d / 2
    rear_y = depth / 2
    front_y = rear_y - strap_t
    pivot_x = -0.11
    pivot_y = -6.09
    web_z = mount_z + end_d / 2 - strap_t
    strap = s3d.extrude(name, s3d.slot(width, end_d), strap_t, both=True)
    strap = s3d.at(strap, rx=90, y=rear_y - strap_t / 2, z=mount_z)
    drill_mounts(strap, bore_d, pitch, rear_y, mount_z)
    radius = nose_d / 2
    angle = 18
    dx = radius * math.cos(math.radians(angle))
    nose_y = pivot_y - radius * math.sin(math.radians(angle))
    root_x = dx + (front_y - nose_y) * math.tan(math.radians(angle))
    profile = s3d.poly(
        [
            (pivot_x - root_x, front_y),
            (pivot_x - dx, nose_y),
            s3d.arc(center=(pivot_x, pivot_y), r=radius, start=180 + angle, end=360 - angle),
            (pivot_x + root_x, front_y),
        ]
    )
    web = s3d.at(s3d.extrude("web", profile, strap_t), z=web_z)
    shaft = s3d.at(s3d.cylinder("stem", stem_d, stem_h), x=pivot_x, y=pivot_y, z=web_z + strap_t)
    ball = s3d.at(s3d.sphere("ball", ball_d), x=pivot_x, y=pivot_y, z=height / 2 - ball_d)
    return s3d.join(strap, web, shaft, ball)


def drill_mounts(ob, d, pitch, y, z):
    return s3d.hole(ob, d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, y, z), normal=(0, 1, 0))))
