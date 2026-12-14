import sand3d as s3d
import math


def flywheel_linkage():
    fixed_support = fixed_support_body()
    flywheel_rotor = rotor(fixed_support, "flywheel_rotor", y=59.4, z=356, rx=-90)
    connecting_rod = rod(flywheel_rotor, "connecting_rod", x=25.9, y=96.59, z=-75.8, rx=-180, rz=-26.47)
    rocker = spinning_rocker(connecting_rod, "rocker", y=-220, rz=-108.28)
    sliding_crank_pin = pin(rocker, "sliding_crank_pin", y=-200, z=-12.19, rx=-180, rz=-14.5)
    return s3d.assembly("flywheel_linkage", fixed_support, flywheel_rotor, connecting_rod, rocker, sliding_crank_pin)


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(flywheel_rotor_body(name), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod = s3d.at(connecting_rod_body(name), on=frame)
    s3d.joint(f"{name}_spin", rod, frame, kind="continuous")
    return rod


def spinning_rocker(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rocker = s3d.at(rocker_body(name), on=frame)
    s3d.joint(f"{name}_spin", rocker, frame, kind="continuous")
    return rocker


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(sliding_crank_pin_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin, frame, kind="prismatic", range=(-3, 3))
    s3d.joint(f"{name}_spin", pin, frame, kind="continuous")
    return pin


def fixed_support_body():
    support_plate_piece = support_plate("support_plate_piece")
    support_plate_piece = s3d.transform(support_plate_piece, x=0, y=-35.4, z=231, rx=0, ry=0, rz=0)
    return s3d.group("fixed_support", support_plate_piece)


def flywheel_rotor_body(name):
    flywheel_piece = flywheel(f"{name}_piece")
    flywheel_piece = s3d.transform(flywheel_piece, x=0, y=0, z=-45.4, rx=90, ry=0, rz=-15.01)
    return s3d.group(name, flywheel_piece)


def connecting_rod_body(name):
    connecting_link_piece = connecting_link(f"{name}_piece")
    connecting_link_piece = s3d.transform(connecting_link_piece, x=0, y=-110, z=4, rx=-90, ry=0, rz=0)
    return s3d.group(name, connecting_link_piece)


def rocker_body(name):
    rocker_link_piece = rocker_link(f"{name}_piece")
    rocker_link_piece = s3d.transform(rocker_link_piece, x=0, y=-100, z=-4, rx=90, ry=0, rz=0)
    return s3d.group(name, rocker_link_piece)


def sliding_crank_pin_body(name):
    crank_pin_piece = crank_pin(f"{name}_piece")
    crank_pin_piece = s3d.transform(crank_pin_piece, x=0, y=0, z=-15, rx=90, ry=0, rz=0)
    return s3d.group(name, crank_pin_piece)


def support_plate(name, width=100, thickness=8, height=350, hole_d=20, cap_d=100):
    radius = cap_d / 2
    straight = height - radius
    plate = s3d.extrude(name, s3d.rect(width, straight), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    plate = s3d.at(plate, z=-radius / 2)
    crown = s3d.extrude("crown", s3d.circle(cap_d), thickness, both=True)
    crown = s3d.at(crown, rx=90)
    crown = s3d.at(crown, z=height / 2 - radius)
    s3d.join(plate, crown)
    s3d.hole(plate, hole_d, on=plate.face("+Y").move(y=height / 2 - radius))
    return plate


def flywheel(name, diameter=304.8, thickness=50.8, bore_d=20, lower_bore_d=16, offset=100):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    s3d.hole(wheel, bore_d, on=s3d.Frame((0, 0, 0), normal=(0, 1, 0)))
    s3d.hole(wheel, lower_bore_d, on=s3d.Frame((0, 0, -offset), normal=(0, 1, 0)))
    return wheel


def connecting_link(name, w=70, t=8, length=290, large_hole=20, small_hole=16, middle_offset=10):
    end_offset = (length - w) / 2
    plate = s3d.extrude(name, s3d.slot(length, w), t, both=True)
    plate = link_bores(plate, end_offset, middle_offset, large_hole, small_hole)
    plate = s3d.transform(plate, rz=90)
    return s3d.transform(plate, rx=90)


def link_bores(plate, end_offset, middle_offset, large_hole, small_hole):
    plate = s3d.hole(plate, large_hole, on=(end_offset, 0))
    plate = s3d.hole(plate, small_hole, on=(-end_offset, 0))
    return s3d.hole(plate, small_hole, on=(middle_offset, 0))


def rocker_link(name, width=60, thickness=8, length=260, bore=16, pitch=200):
    web_length = length - width
    web = s3d.at(s3d.extrude("web", s3d.rect(width, web_length), thickness, both=True), rx=90)
    cap = s3d.at(s3d.cylinder("end", width, thickness), rx=90, y=thickness / 2, z=web_length / 2)
    other = s3d.transform(s3d.copy(cap), mirror="z")
    link = s3d.join(web, cap, other)
    frames = s3d.grid(1, 2, 0, pitch).turn(rx=90)
    s3d.hole(link, bore, on=frames)
    return link


def crank_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(16.0), 30.0, both=True), rx=90)
