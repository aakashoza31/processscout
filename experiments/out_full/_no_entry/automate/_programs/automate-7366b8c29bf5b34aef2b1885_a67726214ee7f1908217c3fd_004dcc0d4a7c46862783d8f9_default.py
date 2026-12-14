import sand3d as s3d
import math


def pin_array_gauge():
    fixed_probe_pins = fixed_probe_pins_body()
    support_carriage = carriage(fixed_probe_pins, "support_carriage", x=5.54, y=6.35, z=17.11, rx=90)
    left_upper_pin = pin(support_carriage, "left_upper_pin", x=6.33, y=-9.5, z=6.35)
    right_upper_pin = pin(support_carriage, "right_upper_pin", x=-0.29, y=21.01, z=6.35)
    middle_upper_pin = pin(support_carriage, "middle_upper_pin", x=11.8, y=0.29, z=6.35)
    left_middle_pin = pin(support_carriage, "left_middle_pin", x=-12.95, y=21.01, z=19.05, range=(-25.4, 0))
    middle_lower_pin = pin(support_carriage, "middle_lower_pin", x=-12.66, range=(-6.4, 0))
    left_lower_pin = pin(support_carriage, "left_lower_pin", x=-19.28, y=9.5, z=6.35)
    right_lower_pin = pin(support_carriage, "right_lower_pin", x=-6.62, y=33.96, z=4.57, range=(-10.9, 0))
    right_middle_pin = pin(support_carriage, "right_middle_pin", x=6.04, y=10.36, z=6.35)
    center_lower_pin = pin(support_carriage, "center_lower_pin", x=-5.47, y=-10.36, z=6.35)
    far_left_pin = pin(support_carriage, "far_left_pin", x=-28.49, y=-10.65, z=6.35)
    return s3d.assembly(
        "pin_array_gauge",
        fixed_probe_pins,
        support_carriage,
        left_upper_pin,
        right_upper_pin,
        middle_upper_pin,
        left_middle_pin,
        middle_lower_pin,
        left_lower_pin,
        right_lower_pin,
        right_middle_pin,
        center_lower_pin,
        far_left_pin,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    support_carriage = s3d.at(support_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", support_carriage, frame, kind="prismatic", range=(0, 18.9))
    return support_carriage


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-12.7, 0)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    pin = s3d.at(pin_body(name), on=frame)
    s3d.joint(f"{name}_slide", pin, frame, kind="prismatic", range=range)
    return pin


def fixed_probe_pins_body():
    probe_pin_1 = s3d.transform(probe_pin("probe_pin_1"), x=5.54, y=6.35, z=17.11, rx=90)
    probe_pin_3 = s3d.transform(probe_pin("probe_pin_3"), x=22.2, y=4.54, z=7.41, rx=90)
    probe_pin_5 = s3d.transform(probe_pin("probe_pin_5"), x=-12.72, y=-6.1, z=6.47, rx=90)
    probe_pin_7 = s3d.transform(probe_pin("probe_pin_7"), x=-18.92, y=-6.08, z=16.52, rx=90)
    probe_pin_8 = s3d.transform(probe_pin("probe_pin_8"), x=-1.06, y=-6.16, z=26.84, rx=90)
    return s3d.group("fixed_probe_pins", probe_pin_1, probe_pin_3, probe_pin_5, probe_pin_7, probe_pin_8)


def support_carriage_body(name):
    piece = s3d.transform(inclined_support(f"{name}_piece"), x=-5.57, y=16.04, z=-6.35, rx=-90)
    return s3d.group(name, piece)


def pin_body(name):
    piece = s3d.transform(probe_pin(f"{name}_piece"), x=0, y=0, z=0, rx=0, ry=0, rz=0)
    return s3d.group(name, piece)


def probe_pin(name):
    return s3d.extrude(name, s3d.circle(7.62), 25.4, both=True)


def inclined_support(name, width=67.1, depth=25.4, height=66.35, bore_d=7.62, pitch=12.7):
    profile = s3d.poly([(-width / 2, -height / 2), (width / 2, -height / 2), (-0.82, height / 2)])
    body = s3d.at(s3d.extrude(name, profile, depth, both=True), rx=90)
    bore_row(body, 5, pitch * 0.9, -0.3, -26.3, bore_d, depth / 2)
    bore_row(body, 4, pitch, -0.9, -15.75, bore_d, depth / 2)
    bore_row(body, 3, pitch, -1.08, -6.1, bore_d, depth / 2)
    bore_row(body, 2, pitch, -1.08, 5.05, bore_d, depth / 2)
    bore_row(body, 1, pitch, -1.08, 17.95, bore_d, depth / 2)
    return body


def bore_row(body, count, pitch, x, z, diameter, length):
    frame = s3d.Frame((x, -length, z), normal=(0, -1, 0), up=(0, 0, 1))
    return s3d.hole(body, diameter, depth=length, on=s3d.grid(count, 1, pitch, on=frame))
