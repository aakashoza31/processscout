import sand3d as s3d
import math


def telescoping_pole():
    fixed_rod = fixed_rod_body()
    sliding_sleeve = sleeve(fixed_rod, "sliding_sleeve", x=-0.03, y=0.01)
    return s3d.assembly(
        "telescoping_pole", fixed_rod, sliding_sleeve, fixed_rod=fixed_rod, sliding_sleeve=sliding_sleeve
    )


def sleeve(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_sleeve = s3d.at(sliding_sleeve_body(f"{name}"), on=frame)
    slide_frame = frame
    s3d.joint(f"{name}_slide", sliding_sleeve, slide_frame, kind="prismatic", range=(0, 1142.4))
    spin_frame = frame
    s3d.joint(f"{name}_spin", sliding_sleeve, spin_frame, kind="continuous")
    return sliding_sleeve


def fixed_rod_body():
    inner_rod_piece = s3d.transform(inner_rod("inner_rod"), x=-0.03, y=0.01, z=2158.39, rx=0, ry=0, rz=0)
    return s3d.group("fixed_rod", inner_rod_piece)


def sliding_sleeve_body(name):
    outer_sleeve_piece = s3d.transform(outer_sleeve(f"{name}_piece"), x=0, y=0, z=1016, rx=0, ry=0, rz=0)
    return s3d.group(name, outer_sleeve_piece)


def inner_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(63.5), 2032.0, both=True))


def outer_sleeve(name, outer_d=82.55, inner_d=76.2, length=2032):
    tube = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    s3d.hole(tube, inner_d, depth=length)
    return tube
