import math

import sand3d as s3d


def left_shield_alone():
    b0 = left_shield_body()
    return s3d.assembly("left_shield_alone", b0)


def left_shield_body():
    return s3d.group(
        "left_shield_body",
        s3d.transform(left_shield("left_shield"), x=0, y=0, z=10.05, rx=0, ry=0, rz=0),
    )


def left_shield(name, w=8.25, d=9.0, h=20.0, t=1.0, short_drop=6.0, step_height=11.0, lip=1.8):
    x = w / 2
    y = d / 2
    z = h / 2
    web = s3d.extrude(name, s3d.poly([(x - t, -z), (x, -z), (x, z), (x - t, z - t)]), d)
    web = s3d.at(web, rx=90, y=y)
    floor = s3d.at(s3d.extrude("floor", s3d.rect(w, d), t), z=-z)
    back = shield_wall("back", w, [(y - t, -z), (y, -z), (y, z), (y - t, z - t)])
    front = shield_wall(
        "short_wall",
        w,
        [
            (-y, -z + short_drop),
            (-y + t / 2, -z + short_drop),
            (-y + t / 2, -z + step_height),
            (-y + lip, -z + step_height),
            (-y + lip, z - t),
            (-y + lip - t, z),
            (-y, z),
        ],
    )
    return s3d.join(web, floor, back, front)


def shield_wall(name, width, outline):
    wall = s3d.extrude(name, s3d.poly(outline), width, both=True)
    return s3d.at(wall, rx=90, rz=90)
