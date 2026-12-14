import sand3d as s3d
import math


def wedge_clamp():
    fixed_wedges = fixed_wedges_body()
    sliding_wedge = wedge(fixed_wedges, "sliding_wedge", x=12.34, y=-24.38, z=50.8)
    return s3d.assembly("wedge_clamp", fixed_wedges, sliding_wedge)


def wedge(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_wedge = s3d.at(sliding_wedge_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_wedge, frame, kind="prismatic", range=(0, 27.5))
    return sliding_wedge


def fixed_wedges_body():
    clamp_wedge_1 = s3d.transform(clamp_wedge("clamp_wedge_1"), x=137.58, y=69.19, z=40.2, rx=0, ry=0, rz=0)
    clamp_wedge_2 = s3d.transform(clamp_wedge("clamp_wedge_2"), x=12.34, y=-69.25, z=38.1, rx=0, ry=0, rz=0)
    clamp_wedge_3 = s3d.transform(clamp_wedge("clamp_wedge_3"), x=-118.26, y=52.52, z=40.2, rx=0, ry=0, rz=0)
    clamp_wedge_5 = s3d.transform(clamp_wedge("clamp_wedge_5"), x=-137.49, y=-58.41, z=40.2, rx=0, ry=0, rz=0)
    return s3d.group("fixed_wedges", clamp_wedge_1, clamp_wedge_2, clamp_wedge_3, clamp_wedge_5)


def sliding_wedge_body(name):
    clamp_wedge_piece = s3d.transform(clamp_wedge(f"{name}_piece"), x=42.36, y=-14.78, z=-38.1, rx=0, ry=0, rz=70.77)
    return s3d.group(name, clamp_wedge_piece)


def clamp_wedge(name, w=120.7, d=84.56, t=25.4, bore=12.7):
    half = w / 2
    base_y = -39.69
    apex_y = 44.87
    profile = s3d.poly([(-half, base_y), (half, base_y), (0, apex_y)])
    body = s3d.extrude(name, profile, t, both=True)
    s3d.hole(body, bore, on=[(-60.06, base_y), (60.06, base_y), (0, apex_y)])
    return body
