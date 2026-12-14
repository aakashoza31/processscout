import math

import sand3d as s3d


def access_door_alone():
    b0 = access_door_body()
    return s3d.assembly("access_door_alone", b0)


def access_door_body():
    return s3d.group(
        "access_door_body",
        s3d.transform(access_door("access_door"), x=0, y=0, z=135.25, rx=0, ry=0, rz=0),
    )


def access_door(
    name, w=225, d=30, h=270.5, rebate_w=64, rebate_h=145, skin=9, relief=3, lip=5, lip_h=10
):
    plate = s3d.extrude(name, s3d.rect(w, h, r=relief / 2), d, both=True)
    plate = s3d.at(plate, rx=90)
    plate = door_rebate(plate, w, d, rebate_w, rebate_h, skin, lip, lip_h)
    plate = edge_reliefs(plate, w, d, relief, h)
    return plate


def door_rebate(ob, w, d, width, height, skin, lip, lip_h):
    tool = s3d.extrude("rebate", s3d.rect(width * 2, height, r=2), d - skin)
    tool = s3d.at(tool, rx=90, x=-w / 2, y=d / 2)
    ob = s3d.cut(ob, tool)
    shelf = s3d.extrude("lip", s3d.rect(width * 2, lip_h), lip)
    shelf = s3d.at(shelf, rx=90, x=-w / 2, y=d / 2, z=height / 2 + lip_h / 2)
    return s3d.cut(ob, shelf)


def edge_reliefs(ob, w, d, relief, h):
    length = 75
    pitch = 135
    frames = s3d.grid(1, 2, 0, pitch, on=s3d.Frame((w / 2 + relief, 0, 0), normal=(0, -1, 0)))
    tool = s3d.extrude("right relief", s3d.rect(relief * 4, length, r=relief), d, both=True)
    tool = s3d.at(tool, on=frames)
    ob = s3d.cut(ob, tool)
    left = s3d.extrude("left relief", s3d.rect(relief * 4, h - 34, r=relief), d, both=True)
    left = s3d.at(left, rx=90, x=-w / 2 - relief)
    return s3d.cut(ob, left)
