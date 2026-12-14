import math
import sand3d as s3d


def twin_spoked_wheels():
    left_wheel = left_wheel_body()
    part_c_body = wheel_axle(left_wheel, "part_c_body", x=-48.46, y=-0.03, z=126.81, ry=90)
    left_hub = sliding_hub(part_c_body, "left_hub", z=-12.03, rx=-180)
    right_wheel = wheel(part_c_body, "right_wheel", z=49.03, rx=180)
    right_hub = sliding_hub(part_c_body, "right_hub", z=108.87, range=(-117.4, 0))
    return s3d.assembly("twin_spoked_wheels", left_wheel, part_c_body, left_hub, right_wheel, right_hub)


def wheel_axle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    axle = s3d.at(part_c_body("part_c_body"), on=frame)
    s3d.joint(f"{name}_slide", axle, frame, kind="prismatic", range=(-0.3, 0))
    return axle


def sliding_hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-118.6, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hub_part = s3d.at(hub_body(name), on=frame)
    s3d.joint(f"{name}_slide", hub_part, frame, kind="prismatic", range=range)
    return hub_part


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_part = s3d.at(right_wheel_body(name), on=frame)
    s3d.joint(f"{name}_slide", wheel_part, frame, kind="prismatic", range=(-1.1, 96.4))
    return wheel_part


def left_wheel_body():
    piece = spoked_wheel("spoked_wheel_1")
    piece = s3d.transform(piece, x=-48.45, y=-0.03, z=126.81, rx=0, ry=85, rz=180)
    return s3d.group("left_wheel", piece)


def part_c_body(name):
    piece = part_c(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=49.03, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def hub_body(name):
    piece = hub(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=0, ry=-5, rz=0)
    return s3d.group(name, piece)


def right_wheel_body(name):
    piece = spoked_wheel(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=-47.65, rx=0, ry=5, rz=0)
    return s3d.group(name, piece)


def spoked_wheel(name, diameter=254, thickness=6.35, bore_d=3.2, window_r=63.5):
    radius = diameter / 2
    hub_r = 40
    inner_r = 84.665
    radial = inner_r - hub_r
    tangential = radial * 0.62
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    opening = s3d.extrude("opening", s3d.rect(radial, tangential), thickness + 2, both=True)
    opening = s3d.at(opening, x=(hub_r + inner_r) / 2)
    openings = s3d.at(opening, on=s3d.ring(5, 0))
    s3d.cut(plate, openings)
    s3d.hole(plate, bore_d)
    return plate


def hub(name):
    ob = s3d.extrude(name, s3d.circle(50.8), 7.46, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob)


def part_c(name):
    return s3d.at(s3d.extrude(name, s3d.circle(6.35), 127.0, both=True), rx=90)
