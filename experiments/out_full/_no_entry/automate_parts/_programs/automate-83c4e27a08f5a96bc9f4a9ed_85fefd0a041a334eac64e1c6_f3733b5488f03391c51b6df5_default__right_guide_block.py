import math

import sand3d as s3d


def right_guide_block_alone():
    b0 = right_guide_block_body()
    return s3d.assembly("right_guide_block_alone", b0)


def right_guide_block_body():
    return s3d.group(
        "right_guide_block_body",
        s3d.transform(right_guide_block("right_guide_block"), x=0, y=0, z=25.99, rx=0, ry=0, rz=0),
    )


def right_guide_block(name, w=175, d=130, h=50, t=10, rail=30, radius=5, notch=60):
    z0 = -25.96
    rear = 62.75
    base = s3d.at(s3d.extrude(name, s3d.rect(w, d), t), y=rear - d / 2, z=z0)
    base = front_relief(base, notch, rear - d, 17.39, t, z0)
    outer = guide_outer(w - 15, rear, z0 + t, h - t, radius)
    inner = guide_cavity(w - 2 * (rail + 7.5), rear - 17, z0 + t, h - t, rail / 2)
    s3d.cut(outer, inner)
    trim = s3d.poly([(-70, 39.71), (-40, 9.71), (40, 9.71), (70, 39.71), (70, 60), (-70, 60)])
    cutter = s3d.at(s3d.extrude("rear_height", trim, d * 2, both=True), rx=90)
    s3d.cut(outer, cutter)
    s3d.join(base, outer)
    return base


def front_relief(ob, width, front, depth, t, z):
    profile = s3d.poly(
        [
            (-width / 2, front + depth),
            (width / 2, front + depth),
            (width / 2 - t, front),
            (-width / 2 + t, front),
        ]
    )
    tool = s3d.at(s3d.extrude("front_relief", profile, t * 2), z=z - t / 2)
    return s3d.cut(ob, tool)


def guide_outer(width, rear, z, height, r):
    front = -22.75
    profile = s3d.poly(
        [
            (front, z),
            (rear, z),
            (rear, z + height),
            (front + 20, z + height),
            (front + 20, z + height - 10),
        ]
    )
    ob = s3d.extrude("guide", profile, width, both=True)
    ob = s3d.at(ob, rx=90, rz=90)
    return s3d.fillet(ob, r)


def guide_cavity(width, back, z, height, flare):
    cross = s3d.poly(
        [
            (-width / 2, z - 1),
            (width / 2, z - 1),
            (width / 2, z),
            (width / 2 + 7, z + 20),
            (width / 2 + flare + 5, z + height + 5),
            (-width / 2 - flare - 5, z + height + 5),
            (-width / 2 - 7, z + 20),
            (-width / 2, z),
        ]
    )
    a = s3d.at(s3d.extrude("opening", cross, 200, both=True), rx=90)
    side = s3d.poly(
        [
            (-100, z - 1),
            (back, z - 1),
            (back, z + 8),
            (back + 20, z + height + 5),
            (-100, z + height + 5),
        ]
    )
    b = s3d.at(s3d.extrude("back_slope", side, 200, both=True), rx=90, rz=90)
    return s3d.intersect(a, b)
