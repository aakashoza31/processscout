import math

import sand3d as s3d


def lego_brick_alone():
    b0 = lego_brick_body()
    return s3d.assembly("lego_brick_alone", b0)


def lego_brick_body():
    return s3d.group(
        "lego_brick_body",
        s3d.transform(lego_brick("lego_brick"), x=0, y=0, z=15.25, rx=0, ry=0, rz=0),
    )


def lego_brick(name, w=60, d=60, h=30.5, wall=1, stud_d=13, stud_h=5, mark_h=0.5):
    pitch = w / 3
    bottom = -h / 2
    body_h = h - stud_h - mark_h
    roof = bottom + body_h
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d), body_h), z=bottom)
    body = s3d.shell(body, wall, open="bottom")
    body = add_studs(body, stud_d, stud_h, pitch, roof, wall)
    return body


def add_studs(body, diameter, height, pitch, roof, wall):
    frames = s3d.grid(3, 3, pitch, pitch)
    studs = s3d.at(s3d.cylinder("stud", diameter, height), on=frames, z=roof)
    body = s3d.join(body, studs)
    bore_frames = s3d.grid(3, 3, pitch, pitch, on=s3d.Frame((0, 0, roof - wall), (0, 0, -1)))
    return s3d.hole(body, diameter - 2 * wall, depth=height, on=bore_frames)
