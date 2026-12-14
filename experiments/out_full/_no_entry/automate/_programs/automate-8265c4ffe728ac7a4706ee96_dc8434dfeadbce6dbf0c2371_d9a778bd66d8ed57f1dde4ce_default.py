import math
import sand3d as s3d


def rack_and_pinion():
    rack_gear_support = rack_gear_support_body()
    mounting_carriage = carriage(rack_gear_support, "mounting_carriage", x=17.62, y=-8.73, z=24.99, rx=90)
    return s3d.assembly("rack_and_pinion", rack_gear_support, mounting_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    mounting_carriage = s3d.at(mounting_carriage_body(f"{name}"), on=frame)
    frame_slide = s3d.local(parent, 17.62, -8.73, 24.99, 90, 0, 0)
    s3d.joint(f"{name}_slide", mounting_carriage, frame_slide, kind="prismatic", range=(0, 7.5))
    s3d.joint(f"{name}_spin", mounting_carriage, frame_slide, kind="continuous")
    return mounting_carriage


def rack_gear_support_body():
    rack_piece = s3d.transform(rack("rack_gear_support_rack"), x=-17.35, y=-6.48, z=9.67)
    pinion_piece = s3d.transform(pinion("rack_gear_support_pinion"), x=17.62, y=-6.48, z=25.05)
    return s3d.group("rack_gear_support", rack_piece, pinion_piece)


def mounting_carriage_body(name):
    piece = s3d.transform(mounting_plate(f"{name}_piece"), x=0, y=0, z=-12.47, rx=-90)
    return s3d.group(name, piece)


def rack(name, length=100.54, thickness=4.5, height=15):
    pitch = length / 32
    tooth_h = height * 0.16
    base_h = height - tooth_h
    base = s3d.extrude(name, s3d.rect(length, thickness), base_h, both=True)
    base = s3d.at(base, z=-tooth_h / 2)
    tooth_profile = s3d.poly([(-pitch * 0.43, 0), (pitch * 0.43, 0), (0, tooth_h)])
    teeth = s3d.extrude("teeth", tooth_profile, thickness, both=True)
    teeth = s3d.at(teeth, on=s3d.grid(32, 1, pitch).move(y=0), z=base_h / 2 - tooth_h / 2)
    s3d.join(base, teeth)
    return base


def mounting_plate(name, width=100, thickness=10, height=50, shaft_d=6, shaft_l=5):
    plate = s3d.at(s3d.extrude(name, s3d.rect(width, thickness / 2), height), z=-height / 2, y=thickness / 4)
    shaft = s3d.extrude("shaft", s3d.circle(shaft_d), shaft_l, both=True)
    shaft = s3d.at(shaft, y=-shaft_l / 2, rx=90)
    s3d.join(plate, shaft)
    return plate


def pinion(name, width=4.5, outside=17, bore_d=6.5, teeth=15):
    module = outside / (teeth + 2)
    gear = s3d.gear(name, teeth, module, width, bore=bore_d)
    gear = s3d.at(gear, rx=90, y=width / 2)
    return s3d.transform(gear, ry=-90)
