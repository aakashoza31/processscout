import math
import sand3d as s3d


def segmented_shaft():
    rear_section = rear_section_body()
    long_section = section(rear_section, "long_section", x=0.02, y=35.54, z=8.04, rx=-90)
    middle_section = spinning_section(long_section, "middle_section", z=-53.5)
    nose_section = spinning_section_(middle_section, "nose_section", z=-11.5)
    return s3d.assembly("segmented_shaft", rear_section, long_section, middle_section, nose_section)


def section(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    long_section = s3d.at(long_section_body(name), on=frame)
    s3d.joint(f"{name}_spin", long_section, frame, kind="continuous")
    return long_section


def spinning_section(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    middle_section = s3d.at(middle_section_body(name), on=frame)
    s3d.joint(f"{name}_spin", middle_section, frame, kind="continuous")
    return middle_section


def spinning_section_(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    nose_section = s3d.at(nose_section_body(name), on=frame)
    s3d.joint(f"{name}_spin", nose_section, frame, kind="continuous")
    return nose_section


def rear_section_body():
    end_shaft_piece = s3d.transform(end_shaft("end_shaft_piece"), x=0.02, y=45.54, z=8.04)
    return s3d.group("rear_section", end_shaft_piece)


def long_section_body(name):
    piece = s3d.transform(long_shaft(f"{name}_piece"), z=-21, rx=90)
    return s3d.group(name, piece)


def middle_section_body(name):
    piece = s3d.transform(middle_shaft(f"{name}_piece"), rx=90)
    return s3d.group(name, piece)


def nose_section_body(name):
    piece = s3d.transform(tapered_tip(f"{name}_piece"), z=-13, rx=180)
    return s3d.group(name, piece)


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def tapered_tip(name, d_top=16, h=26, half_angle=2.2):
    d_bottom = d_top - 2 * h * math.tan(math.radians(half_angle))
    tip = s3d.at(s3d.cone(name, d_top, h, d2=d_bottom), z=-h / 2)
    return tip


def middle_shaft(name):
    return rod(name, 16, 23)


def long_shaft(name):
    return rod(name, 16, 42)


def end_shaft(name):
    return rod(name, 16, 20)
