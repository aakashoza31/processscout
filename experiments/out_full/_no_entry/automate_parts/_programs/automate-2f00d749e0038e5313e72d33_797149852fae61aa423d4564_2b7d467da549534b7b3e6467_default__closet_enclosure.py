import math

import sand3d as s3d


def closet_enclosure_alone():
    b0 = closet_enclosure_body()
    return s3d.assembly("closet_enclosure_alone", b0)


def closet_enclosure_body():
    return s3d.group(
        "closet_enclosure_body",
        s3d.transform(closet_enclosure("closet_enclosure"), x=0, y=0, z=1206.5, rx=0, ry=0, rz=0),
    )


def closet_enclosure(name, w=1511.3, d=1333.5, h=2413, t=6.35, door_w=889, door_h=1981.2):
    enclosure = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    enclosure = s3d.shell(enclosure, t, open="top bottom")
    return doorway(enclosure, w, d, h, t, door_w, door_h)


def doorway(ob, w, d, h, t, width, height):
    tool = s3d.extrude("doorway", s3d.rect(width, t * 2), height)
    tool = s3d.at(tool, x=-w / 2 + t + width / 2, y=-d / 2 + t / 2, z=-h / 2 + t)
    return s3d.cut(ob, tool)
