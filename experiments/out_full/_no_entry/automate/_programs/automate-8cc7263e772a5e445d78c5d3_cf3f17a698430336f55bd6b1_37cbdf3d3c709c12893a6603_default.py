import math
import sand3d as s3d


def pole_support():
    support = support_body()
    sliding_pole = sliding_pole_(support, "sliding_pole", y=226.7, z=1523.3)
    return s3d.assembly("pole_support", support, sliding_pole)


def sliding_pole_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_pole = s3d.at(sliding_pole_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_pole, frame, kind="prismatic", range=(-259.1, 259.1))
    return sliding_pole


def support_body():
    support_bracket_piece = s3d.transform(support_bracket("support_bracket_piece"), x=0, y=-11.42, z=1294.7)
    return s3d.group("support", support_bracket_piece)


def sliding_pole_body(name):
    pole_piece = s3d.transform(pole(f"{name}_pole"), x=0, y=10.67, z=-227.87)
    pole_collar_piece = s3d.transform(pole_collar(f"{name}_pole_collar"), x=0, y=10.67, z=-1520.1)
    return s3d.group(name, pole_piece, pole_collar_piece)


def support_bracket(name, width=609.6, depth=476.25, height=457.2, t=19.05):
    rail = s3d.extrude("rail", s3d.rect(width, t), t, both=True)
    rail = s3d.at(rail, y=-depth / 2 + t / 2, z=-height / 2 + t / 2)
    base = s3d.extrude("base", s3d.rect(t, depth), t, both=True)
    base = s3d.at(base, z=-height / 2 + t / 2)
    upright = s3d.extrude("upright", s3d.rect(t, t), height, both=True)
    upright = s3d.at(upright, y=depth / 2 - t / 2)
    s3d.join(rail, base, upright)
    return rail


def pole(name, d=21.34, length=2590.8, bore_d=15.8):
    shaft = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(shaft, bore_d, depth=length)
    return shaft


def pole_collar(name):
    ob = s3d.extrude(name, s3d.circle(24.38), 6.35, both=True)
    s3d.hole(ob, 21.34)
    return s3d.at(ob)
