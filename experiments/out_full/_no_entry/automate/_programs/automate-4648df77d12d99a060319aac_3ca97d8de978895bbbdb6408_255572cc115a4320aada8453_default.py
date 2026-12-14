import math
import sand3d as s3d


def hand_winch():
    axle_support = axle_support_body()
    crank_assembly = crank(axle_support, "crank_assembly", x=-5.97, y=-0.85, z=22.91, ry=-90)
    return s3d.assembly("hand_winch", axle_support, crank_assembly, crank_assembly=crank_assembly)


def crank(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_assembly = s3d.at(crank_assembly_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", crank_assembly, frame, kind="continuous")
    return crank_assembly


def axle_support_body():
    axle_1 = axle("axle_1")
    axle_1 = s3d.transform(axle_1, x=15.82, y=-0.85, z=22.91)
    axle_2 = axle("axle_2")
    axle_2 = s3d.transform(axle_2, x=15.82, y=-0.85, z=22.91)
    return s3d.group("axle_support", axle_1, axle_2)


def crank_assembly_body(name):
    crank_handle_piece = crank_handle(f"{name}_crank_handle")
    crank_handle_piece = s3d.transform(crank_handle_piece, x=0.32, y=16.25, z=5.83, ry=-90, rz=88.88)
    crank_wheel_piece = crank_wheel(f"{name}_crank_wheel")
    crank_wheel_piece = s3d.transform(crank_wheel_piece, z=-10, rx=90, rz=88.88)
    return s3d.group(name, crank_handle_piece, crank_wheel_piece)


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 43.59, both=True), ry=90)


def crank_handle(name, length=51.65, shaft_d=7.87, shaft_l=20.17, grip_d=16.3):
    start = -length / 2 + shaft_l
    grip_l = length - shaft_l
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), ry=90, x=-length / 2 + shaft_l / 2)
    grip = bowed_grip("grip", grip_l, shaft_d, grip_d)
    grip = s3d.at(grip, ry=90, x=start)
    return s3d.join(shaft, grip)


def bowed_grip(name, length, end_d, max_d):
    outline = s3d.poly(
        [(0, 0), (end_d / 2, 0), s3d.arc(through=(max_d / 2, length / 2), to=(end_d / 2, length)), (0, length)]
    )
    return s3d.revolve(name, outline)


def crank_wheel(name, d=45, depth=20, bore=8, center_bore=20, offset=16.25):
    wheel = s3d.extrude(name, s3d.circle(d), depth, both=True)
    wheel = s3d.at(wheel, rx=90)
    face = s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0), up=(0, 0, 1))
    s3d.hole(wheel, center_bore, on=face)
    s3d.hole(wheel, bore, on=[face.move(x=-offset), face.move(x=offset)])
    return wheel
