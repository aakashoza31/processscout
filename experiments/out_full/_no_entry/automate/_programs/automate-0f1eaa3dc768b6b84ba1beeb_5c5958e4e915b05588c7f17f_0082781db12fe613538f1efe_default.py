import math
import sand3d as s3d


def bayonet_coupling():
    fixed_half = fixed_half_body()
    moving_half = bayonet_half(fixed_half, "moving_half", x=0.02, y=0.03, z=14.21)
    return s3d.assembly("bayonet_coupling", fixed_half, moving_half)


def bayonet_half(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_half = s3d.at(moving_half_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_half, frame, kind="prismatic", range=(0, 2.8))
    s3d.joint(f"{name}_spin", moving_half, frame, kind="continuous")
    return moving_half


def fixed_half_body():
    bayonet_coupler_1 = bayonet_coupler("fixed_half_piece")
    bayonet_coupler_1 = s3d.transform(bayonet_coupler_1, x=0.02, y=0.03, z=11.31, rx=180, ry=0, rz=0)
    return s3d.group("fixed_half", bayonet_coupler_1)


def moving_half_body(name):
    piece = bayonet_coupler(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-5.7, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def bayonet_coupler(name, d=52, h=17, bore_d=22, lug_d=27, t=2, key_angle=40, key_end=13.52):
    flange = s3d.at(s3d.cylinder(name, d - t, t), z=-h / 2)
    tab = s3d.revolve("tab", [(0, 0), (d / 2, 0), (d / 2, t), (0, t)], angle=10)
    tabs = s3d.at(tab, on=s3d.ring(4, 0, start=-5), z=-h / 2)
    s3d.join(flange, tabs)
    collar = s3d.at(s3d.cylinder("collar", lug_d, h - t), z=-h / 2 + t)
    s3d.join(flange, collar)
    s3d.hole(flange, bore_d)
    cut_keyways(flange, h, key_angle, key_end)
    return flange


def cut_keyways(ob, h, angle, end):
    half_width = end * math.tan(math.radians(angle / 2))
    profile = s3d.poly([(0, 0), (-half_width, end), (half_width, end)])
    tool = s3d.extrude("keyway", profile, h, both=True)
    return s3d.cut(ob, s3d.at(tool, on=s3d.ring(5, 0)))
