import math
import sand3d as s3d


def console_table():
    top = top_body()
    left_leg = leg(top, "left_leg", x=-111.77, y=0.04, z=847.23, rx=90, ry=-0.06)
    right_leg = leg(top, "right_leg", x=-111.77, y=672.69, z=847.23, rx=90, ry=-0.06, range=(-70.4, 742.4))
    return s3d.assembly("console_table", top, left_leg, right_leg)


def leg(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-743.1, 69.7)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    leg_body_result = s3d.at(leg_body(name), on=frame)
    s3d.joint(f"{name}_slide", leg_body_result, frame, kind="prismatic", range=range)
    return leg_body_result


def top_body():
    top_body_piece = tabletop("top_body_piece")
    top_body_piece = s3d.transform(top_body_piece, x=-111.79, y=0.04, z=872.63, ry=-0.06)
    return s3d.group("top_body", top_body_piece)


def leg_body(name):
    leg_body_piece = table_leg(f"{name}_piece")
    leg_body_piece = s3d.transform(leg_body_piece, x=161.25, y=-417.2, z=336.7, ry=-90, rz=-75.06)
    return s3d.group(name, leg_body_piece)


def tabletop(name):
    return s3d.extrude(name, s3d.rect(152.4, 914.4), 50.8, both=True)


def table_leg(name, w=101.6, d=50.8, h=877.16):
    slope = d * 0.26 / 0.97
    profile = s3d.poly(
        [
            (0, -d / 2),
            (-slope, d / 2),
            (-(h - slope), d / 2),
            (-h, -d / 2),
        ]
    )
    leg = s3d.extrude(name, profile, w, both=True)
    leg = s3d.at(leg, ry=90, z=-h / 2)
    return leg
