import math
import sand3d as s3d


def slotted_wheel_mechanism():
    support = support_body()
    wheel_carrier = wheel(support, "wheel_carrier", x=-45.42, y=-0.02, z=31.45, rx=95.76)
    shaft_carrier = shaft(wheel_carrier, "shaft_carrier", x=-4, y=-14.92, z=1.5, rx=90, ry=73, rz=90)
    return s3d.assembly("slotted_wheel_mechanism", support, wheel_carrier, shaft_carrier)


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_carrier = s3d.at(wheel_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", wheel_carrier, frame, kind="continuous")
    return wheel_carrier


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft_carrier = s3d.at(shaft_carrier_body(name), on=frame)
    s3d.joint(f"{name}_spin", shaft_carrier, frame, kind="continuous")
    return shaft_carrier


def support_body():
    forked_clip_piece = forked_clip("forked_clip")
    forked_clip_piece = s3d.transform(forked_clip_piece, x=-45.41, y=-1.5, z=31.17, rx=5.77, ry=-2.94, rz=-0.3)
    return s3d.group("support", forked_clip_piece)


def wheel_carrier_body(name):
    piece = slotted_wheel(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=-14.96, z=1.5, rx=-90, ry=0, rz=0)
    return s3d.group(name, piece)


def shaft_carrier_body(name):
    piece = drive_shaft(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=50, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def forked_clip(name, w=10, d=3, h=8, bore_d=6, slot_w=1):
    shoulder = w / 2 - h / 2
    inner = bore_d / 2 - slot_w
    profile = s3d.poly(
        [
            (-w / 2, h / 2),
            (-w / 2, shoulder),
            s3d.arc(center=(0, shoulder), r=w / 2, start=180, end=360),
            (w / 2, h / 2),
            (bore_d / 2, h / 2),
            (bore_d / 2, shoulder),
            (inner, shoulder),
            (inner, h / 2),
            (-inner, h / 2),
            (-inner, shoulder),
            (-bore_d / 2, shoulder),
            (-bore_d / 2, h / 2),
        ]
    )
    part = s3d.at(s3d.extrude(name, profile, d, both=True), rx=90)
    saddle_z = h / 2 + math.sqrt((bore_d / 2) ** 2 - inner**2)
    return saddle(part, bore_d, d, saddle_z)


def saddle(part, diameter, depth, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, -depth / 2, height), normal=(0, -1, 0)), depth=depth)


def drive_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(10.0), 100.0, both=True), ry=90)


def slotted_wheel(name, thickness=8, diameter=30, bore_d=10):
    center_z = 0.04
    slot_width = 3
    slot_floor = 9.96
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), ry=90, z=center_z)
    s3d.hole(wheel, bore_d, on=s3d.bbox(wheel, "+X"))
    slot = s3d.extrude("slot", s3d.rect(thickness, slot_width), diameter / 2 - slot_floor + 1)
    slot = s3d.at(slot, z=slot_floor)
    s3d.cut(wheel, slot)
    return wheel
