import math

import sand3d as s3d


def sliding_latch_alone():
    b0 = sliding_latch_body()
    return s3d.assembly("sliding_latch_alone", b0)


def sliding_latch_body():
    return s3d.group(
        "sliding_latch_body",
        s3d.transform(sliding_latch("sliding_latch"), x=0, y=0, z=85.09, rx=0, ry=0, rz=0),
    )


def sliding_latch(name, w=30.48, d=45.72, h=170.18, wall=5.08, head=25.4, foot=7.62, relief_z=6.4):
    half = h / 2
    back = -d / 2
    front = d / 2 - wall / 4
    rail = -wall / 4
    inner_back = back + wall
    heel = back + w / 2 - wall / 2
    pts = [
        (back, half),
        (front, half),
        (front, half - head),
        (rail, half - head),
        (rail, -half + head - wall),
        (-rail, -half + head - wall),
        (-rail, -half),
        (heel, -half),
        (heel, -half + wall),
        (heel + wall / 2, -half + wall),
        (heel + wall / 2, relief_z),
        (back, relief_z),
    ]
    body = s3d.extrude(name, s3d.poly(pts), w, both=True)
    body = s3d.at(body, rx=90, rz=90)
    body = circular_relief(body, w, back - wall / 4, relief_z)
    body = frame_opening(body, w - 2 * wall, inner_back, rail, h)
    return body


def circular_relief(ob, diameter, y, z):
    return s3d.hole(ob, diameter, on=s3d.Frame((diameter / 2, y, z), normal=(1, 0, 0)))


def frame_opening(ob, width, back, front, height):
    tool = s3d.extrude("frame opening", s3d.rect(width, front - back), height, both=True)
    return s3d.cut(ob, s3d.at(tool, y=(front + back) / 2))
