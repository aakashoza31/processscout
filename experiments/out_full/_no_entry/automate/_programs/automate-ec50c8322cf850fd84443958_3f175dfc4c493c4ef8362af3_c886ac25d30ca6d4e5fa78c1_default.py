import sand3d as s3d
import math


def three_wedge_linkage():
    base_wedge = base_wedge_body()
    sliding_wedge = slider(base_wedge, "sliding_wedge", x=27.97, y=22.61, z=25.4)
    rotating_wedge = rotor(base_wedge, "rotating_wedge", x=-72.79, y=5.64, z=25.4)
    return s3d.assembly("three_wedge_linkage", base_wedge, sliding_wedge, rotating_wedge)


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_wedge = s3d.at(wedge_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_wedge, frame, kind="prismatic", range=(-5.1, 5.1))
    return sliding_wedge


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_wedge = s3d.at(wedge_body(name, rz=90.44, x=-19.14, y=-50.53), on=frame)
    s3d.joint(f"{name}_spin", rotating_wedge, frame, kind="continuous")
    return rotating_wedge


def base_wedge_body():
    triangular_wedge_3 = triangular_wedge("triangular_wedge_3")
    triangular_wedge_3 = s3d.transform(triangular_wedge_3, x=-22.41, y=42.14, z=25.4)
    return s3d.group("base_wedge", triangular_wedge_3)


def wedge_body(name, x=50.38, y=36.5, rz=0):
    piece = triangular_wedge(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, rz=rz)
    return s3d.group(name, piece)


def triangular_wedge(name, w=100.75, d=73.01, h=50.8):
    profile = s3d.poly([(-w / 2, -d / 2), (w / 6, d / 2), (w / 2, -0.27 * d)])
    return s3d.extrude(name, profile, h, both=True)
