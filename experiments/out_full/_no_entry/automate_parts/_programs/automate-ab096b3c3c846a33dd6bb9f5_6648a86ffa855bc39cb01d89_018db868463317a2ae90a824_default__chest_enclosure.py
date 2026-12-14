import math

import sand3d as s3d


def chest_enclosure_alone():
    b0 = chest_enclosure_body()
    return s3d.assembly("chest_enclosure_alone", b0)


def chest_enclosure_body():
    return s3d.group(
        "chest_enclosure_body",
        s3d.transform(chest_enclosure("chest_enclosure"), x=0, y=0, z=307.5, rx=0, ry=0, rz=0),
    )


def chest_enclosure(name, w=850, d=660, h=615):
    t = 30
    wall_h = h - t
    zc = -t / 2
    left = s3d.extrude("left", s3d.rect(90, d), wall_h, both=True)
    left = s3d.at(left, x=-w / 2 + 45, z=zc)
    right = s3d.extrude("right", s3d.rect(75, d), wall_h, both=True)
    right = s3d.at(right, x=w / 2 - 37.5, z=zc)
    divider = s3d.extrude("divider", s3d.rect(t, d), wall_h, both=True)
    divider = s3d.at(divider, x=230, z=zc)
    back = s3d.extrude("back", s3d.rect(w, 50), wall_h, both=True)
    back = s3d.at(back, y=d / 2 - 25, z=zc)
    return s3d.join(left, right, divider, back)
