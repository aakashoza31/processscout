import math

import sand3d as s3d


def handle_rod_alone():
    b0 = handle_rod_body()
    return s3d.assembly("handle_rod_alone", b0)


def handle_rod_body():
    return s3d.group(
        "handle_rod_body",
        s3d.transform(handle_rod("handle_rod"), x=0, y=0, z=150, rx=0, ry=0, rz=0),
    )


def handle_rod(name, width=30, depth=25, length=300, shaft_d=30, bore_d=20):
    stem_width = width * 2 / 3
    bar = s3d.extrude(name, s3d.rect(stem_width, depth), length, both=True)
    boss = s3d.at(s3d.extrude("boss", s3d.circle(shaft_d), depth, both=True), rx=90)
    s3d.join(bar, boss)
    bore = s3d.at(s3d.extrude("bore", s3d.circle(bore_d), depth, both=True), rx=90)
    s3d.cut(bar, bore)
    return bar
