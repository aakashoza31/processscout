import sand3d as s3d
import math


def scissors():
    fixed_blade = fixed_blade_body()
    moving_blade = blade(fixed_blade, "moving_blade", x=-3.99, y=0.04, z=52.1, rx=90)
    return s3d.assembly("scissors", fixed_blade, moving_blade)


def blade(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_blade = s3d.at(moving_blade_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", moving_blade, frame, kind="continuous")
    return moving_blade


def fixed_blade_body():
    scissor_blade_1 = s3d.transform(scissor_blade("scissor_blade_1"), x=-0.02, y=0.04, z=31.07)
    return s3d.group("fixed_blade", scissor_blade_1)


def moving_blade_body(name):
    moving_blade_piece = s3d.transform(scissor_blade(f"{name}_piece"), x=3.97, y=21.03, z=0, rx=90)
    return s3d.group(name, moving_blade_piece)


def scissor_blade(name, length=192.06, thickness=8, height=62.06, handle_d=50, bore_d=30, neck_r=20, belly_r=47.915):
    cx = -(length - handle_d) / 2 + 2.06
    cz = -height / 2 + handle_d / 2 + 2.06
    handle = s3d.extrude(name, s3d.circle(handle_d), thickness, both=True)
    handle = s3d.fillet(handle, 1, edges="top bottom")
    handle = handle_bore(handle, bore_d, 3)
    handle = s3d.at(handle, rx=90, x=cx, z=cz)
    blade = blade_outline("blade", length, neck_r, belly_r)
    blade = s3d.at(blade, rx=90)
    return s3d.join(handle, blade)


def handle_bore(ob, diameter, radius):
    ob = s3d.hole(ob, diameter)
    return s3d.fillet(ob, radius, edges="hole")


def blade_outline(name, length, neck_r, belly_r):
    profile = s3d.poly(
        [
            (-54, 13),
            s3d.arc(center=(-39.27, 29.84), r=neck_r, start=228, end=332),
            s3d.arc(center=(-3.97, 11.03), r=neck_r, start=152, end=90),
            (length / 2, 21.03),
            (-3.91, 11.025),
            s3d.arc(center=(-3.91, -36.89), r=belly_r, start=90, end=153),
            (-54, -16),
        ]
    )
    return s3d.extrude(name, profile, 3)
