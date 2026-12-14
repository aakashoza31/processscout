import math
import sand3d as s3d


def wheeled_cart():
    left_wheel = left_wheel_body()
    axle_carrier = carrier(left_wheel, "axle_carrier", x=0.03, y=48.39, z=41.27, rx=90)
    right_wheel = sliding_wheel(axle_carrier, "right_wheel", z=102.62, rx=180)
    part_b = spinning_body(axle_carrier, "part_b_body", z=51.31)
    return s3d.assembly("wheeled_cart", left_wheel, axle_carrier, right_wheel, part_b)


def carrier(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle_carrier = s3d.at(axle_carrier_body(name), on=frame)
    s3d.joint(f"{name}_slide", axle_carrier, frame, kind="prismatic", range=(-15.7, 0))
    return axle_carrier


def sliding_wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body = s3d.at(right_wheel_body(name), on=frame)
    s3d.joint(f"{name}_slide", wheel_body, frame, kind="prismatic", range=(0, 87))
    return wheel_body


def spinning_body(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(part_b_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def left_wheel_body():
    wheel_piece = wheel("wheel_1")
    wheel_piece = s3d.transform(wheel_piece, x=0.03, y=51.35, z=41.27)
    return s3d.group("left_wheel", wheel_piece)


def axle_carrier_body(name):
    piece = axle(f"{name}_piece")
    piece = s3d.transform(piece, z=51.31, rx=90)
    return s3d.group(name, piece)


def right_wheel_body(name):
    piece = wheel(f"{name}_piece")
    piece = s3d.transform(piece, z=2.96, rx=90)
    return s3d.group(name, piece)


def part_b_body(name):
    piece = chassis(f"{name}_piece")
    piece = s3d.transform(piece, x=0.42, ry=90)
    return s3d.group(name, piece)


def wheel(
    name, d=76.2, width=25.4, inner_d=50.8, web_t=7.11, bore_d=19.56, round_r=5.08, web_offset=0.51, window_d=22.5
):
    rim = s3d.tube(name, d, inner_d, width)
    rim = s3d.fillet(rim, round_r, edges="all")
    rim = s3d.at(rim, rx=90, y=width / 2)
    web = s3d.extrude("web", s3d.circle(inner_d), web_t, both=True)
    web = spoke_windows(web, window_d, inner_d / 2, bore_d)
    web = s3d.at(web, rx=90, y=web_offset)
    return s3d.join(rim, web)


def spoke_windows(web, window_d, pitch_r, bore_d):
    s3d.hole(web, window_d, on=s3d.ring(4, pitch_r, start=45))
    s3d.hole(web, bore_d)
    return web


def chassis(name, width=61.36, depth=70.85, height=27.43, bore_d=19.05, floor=7.62, wall=9.1):
    outer = s3d.at(s3d.extrude(name, s3d.polygon(6, depth), height, both=True), rz=90)
    cavity = s3d.extrude("cavity", s3d.polygon(6, depth - 2 * wall), height - floor)
    cavity = s3d.at(cavity, z=-height / 2 + floor, rz=90)
    s3d.cut(outer, cavity)
    s3d.hole(outer, bore_d, on=s3d.Frame((0, 0, -0.42), normal=(1, 0, 0)))
    return outer


def axle(name):
    return s3d.at(s3d.extrude(name, s3d.circle(19.56), 102.62, both=True), rx=90)
