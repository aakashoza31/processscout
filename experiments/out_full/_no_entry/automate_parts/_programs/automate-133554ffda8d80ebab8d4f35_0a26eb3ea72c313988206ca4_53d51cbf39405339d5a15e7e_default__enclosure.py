import math

import sand3d as s3d


def enclosure_alone():
    b0 = enclosure_body()
    return s3d.assembly("enclosure_alone", b0)


def enclosure_body():
    return s3d.group(
        "enclosure_body",
        s3d.transform(enclosure("enclosure"), x=0, y=0, z=21, rx=0, ry=0, rz=0),
    )


def enclosure(
    name,
    w=150,
    d=100,
    h=42,
    wall=4,
    side_wall=3.23,
    floor_gap=0.38,
    post=10,
    step=9,
    pad_inner=36,
    pad_front=-15.21,
    pad_back=23,
    bore_d=25,
    bore_z=12,
    bore_y=-0.39,
    screw_d=7,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cavity = s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * side_wall), h, both=True)
    body = s3d.cut(body, cavity)
    floor = s3d.at(s3d.box("floor", w - 2 * wall, d - 2 * (side_wall + floor_gap), wall), z=-h / 2)
    body = s3d.join(body, floor)
    body = corner_posts(body, w, d, h, wall, side_wall, post, screw_d)
    body = floor_steps(body, w, h, wall, step, pad_inner, pad_front, pad_back)
    body = cable_bore(body, w, bore_d, bore_y, bore_z)
    return body


def corner_posts(body, w, d, h, wall, side_wall, post, screw_d):
    frames = s3d.grid(2, 2, w - 2 * wall - post, d - 2 * side_wall - post)
    tool = s3d.at(s3d.box("post", post, post, h - wall), z=-h / 2 + wall)
    body = s3d.join(body, s3d.at(tool, on=frames))
    return s3d.hole(body, screw_d, on=frames)


def floor_steps(body, w, h, wall, step, inner, front, back):
    width = w / 2 - wall - inner
    pad = s3d.at(
        s3d.box("raised_floor", width, back - front, step),
        x=inner + width / 2,
        y=(front + back) / 2,
        z=-h / 2 + wall,
    )
    return s3d.join(body, pad, s3d.transform(s3d.copy(pad), mirror="x"))


def cable_bore(body, w, diameter, y, z):
    return s3d.hole(body, diameter, on=s3d.Frame((w / 2, y, z), normal=(1, 0, 0)))
