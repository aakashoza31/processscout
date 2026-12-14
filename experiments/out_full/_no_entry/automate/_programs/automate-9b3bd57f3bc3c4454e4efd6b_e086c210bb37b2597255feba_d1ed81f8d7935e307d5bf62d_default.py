import math
import sand3d as s3d


def three_wedge_linkage():
    base_wedge = base_wedge_body()
    pivoting_wedge = rocker(base_wedge, "pivoting_wedge", x=-45.31, y=-39.16, z=35.27, rx=90, rz=22.8)
    sliding_wedge = slider(base_wedge, "sliding_wedge", x=30.99, y=33.67, z=35.27, rx=90, rz=22.8)
    return s3d.assembly("three_wedge_linkage", base_wedge, pivoting_wedge, sliding_wedge)


def rocker(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wedge_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wedge_body(name, x=56.96, y=0, z=18.78, rz=0), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 0.5))
    return body


def base_wedge_body():
    triangular_wedge_1 = triangular_wedge("base_wedge_piece")
    triangular_wedge_1 = s3d.transform(triangular_wedge_1, x=0.12, y=-0.24, z=35.27)
    return s3d.group("base_wedge", triangular_wedge_1)


def wedge_body(name, x=-41.6, y=-0.12, z=-18.27, rz=0.16):
    piece = triangular_wedge(f"{name}_piece")
    piece = s3d.transform(piece, x=x, y=y, z=z, rx=-90, ry=-22.8, rz=rz)
    return s3d.group(name, piece)


def triangular_wedge(name, w=90.86, d=77.84, h=70):
    profile = s3d.poly([(-w / 2, -d / 2), (w / 2, 0), (w / 2 * 0.1, d / 2)])
    solid = s3d.extrude(name, profile, h)
    return s3d.at(solid, z=-h / 2)
