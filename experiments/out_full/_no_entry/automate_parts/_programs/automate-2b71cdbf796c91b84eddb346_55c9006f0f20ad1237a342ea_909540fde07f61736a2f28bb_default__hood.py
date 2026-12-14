import math

import sand3d as s3d


def hood_alone():
    b0 = hood_body()
    return s3d.assembly("hood_alone", b0)


def hood_body():
    return s3d.group(
        "hood_body",
        s3d.transform(hood("hood"), x=0, y=0, z=17.75, rx=0, ry=0, rz=0),
    )


def hood(
    name, w=103.41, d=25.4, h=19.05, radius=149.585, shoulder=5.08, tab=6.35, step=2.54, bore=3.17
):
    left = -54.73
    bottom = -13.74
    cx = -16.84
    cz = -144.15
    right = left + w
    top = bottom + h
    outline = s3d.poly(
        [
            (left, bottom + tab),
            (left + tab, bottom + tab),
            (left + tab, bottom),
            (-22, bottom),
            s3d.spline([(-22, bottom), (-3.93, bottom + 1.3), (18, bottom + 1.3), (35.98, bottom)]),
            (35.98, bottom + step),
            (right, bottom + step),
            (right, top),
            (left + tab, top),
            (left + tab, top - tab),
            (left, top - tab),
        ]
    )
    blank = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    blank = trim_tongue(blank, left, bottom, tab, d, h)
    roof = rounded_roof(radius, d, shoulder, cx, cz, left)
    blank = s3d.intersect(blank, roof)
    return s3d.hole(blank, bore, on=s3d.Frame((-3.93, 0, -9.93), normal=(0, 1, 0)))


def trim_tongue(ob, left, bottom, tab, width, height):
    tool = s3d.at(
        s3d.extrude("tongue_sides", s3d.rect(tab, width / 2), height, both=True),
        x=left + tab / 2,
        y=width / 2,
        z=bottom + height / 2,
    )
    other = s3d.transform(s3d.copy(tool), mirror="y")
    return s3d.cut(ob, tool, other)


def rounded_roof(radius, width, fillet_r, x, z, left):
    roof = s3d.cylinder("roof", 2 * radius, width)
    roof = s3d.fillet(roof, fillet_r, edges="top bottom")
    roof = s3d.at(roof, rx=90, x=x, y=width / 2, z=z)
    roof = s3d.split(roof, s3d.Frame((x, 0, z), normal=(1, 0, 0)))
    allowance = width / 1000
    rear = s3d.extrude(
        "rear_roof", s3d.rect(width + allowance, 2 * radius, r=fillet_r), x - left + allowance
    )
    rear = s3d.at(rear, rx=90, rz=90, x=left - allowance, z=z)
    return s3d.join(roof, rear)
