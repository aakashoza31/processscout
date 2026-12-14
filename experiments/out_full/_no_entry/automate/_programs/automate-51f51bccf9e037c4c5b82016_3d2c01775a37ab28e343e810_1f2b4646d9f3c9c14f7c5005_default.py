import sand3d as s3d
import math


def telescoping_post():
    housing = housing_body()
    extension_rod = rod(housing, "extension_rod", y=-0.04, z=1206.96)
    return s3d.assembly("telescoping_post", housing, extension_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    extension_rod = s3d.at(extension_rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", extension_rod, frame, kind="prismatic", range=(-107, 0))
    return extension_rod


def housing_body():
    outer_tube_piece = outer_tube("housing_piece")
    outer_tube_piece = s3d.transform(outer_tube_piece, x=0, y=-0.04, z=578.46, rx=0, ry=0, rz=0)
    return s3d.group("housing", outer_tube_piece)


def extension_rod_body(name):
    piece = inner_rod(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-550, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def outer_tube(name, w=75, d=75, length=1157, bore_d=20, bore_l=1100, boss_d=50, boss_h=33):
    body = s3d.extrude(name, s3d.rect(w, d, r=4), length, both=True)
    s3d.hole(body, bore_d, depth=bore_l, on=s3d.bbox(body, "+Z"))
    boss = s3d.at(s3d.cylinder(name + "_boss", boss_d, boss_h), z=length / 2 - boss_h)
    s3d.join(body, boss)
    return body


def inner_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 1100.0, both=True))
