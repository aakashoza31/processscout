import math

import sand3d as s3d


def forked_mount_alone():
    b0 = forked_mount_body()
    return s3d.assembly("forked_mount_alone", b0)


def forked_mount_body():
    return s3d.group(
        "forked_mount_body",
        s3d.transform(forked_mount("forked_mount"), x=0, y=0, z=34.91, rx=0, ry=0, rz=0),
    )


def forked_mount(
    name,
    width=84.6,
    depth=35,
    height=69.83,
    shoulder_d=28,
    shoulder_x=28.3,
    notch_d=20,
    notch_x=41.34,
    notch_z=0.77,
    foot_d=12.7,
    foot_x=35.02,
    foot_z=-28.56,
    bridge_z=8.91,
    bore_y=2.93,
):
    top = height / 2
    shoulder_z = top - shoulder_d / 2
    tangent = math.degrees(math.atan2(notch_z - shoulder_z, notch_x - shoulder_x))
    lean = 20
    foot_r = foot_d / 2
    outline = s3d.poly(
        [
            (0, top),
            (shoulder_x, top),
            s3d.arc(center=(shoulder_x, shoulder_z), r=shoulder_d / 2, start=90, end=tangent),
            s3d.arc(center=(notch_x, notch_z), r=notch_d / 2, start=tangent + 180, end=180 + lean),
            (
                foot_x + foot_r * math.cos(math.radians(lean)),
                foot_z + foot_r * math.sin(math.radians(lean)),
            ),
            s3d.arc(center=(foot_x, foot_z), r=foot_r, start=lean, end=lean - 180),
            (24, -14),
            (19, 6),
            (15.3, bridge_z),
            (0, bridge_z),
        ]
    )
    half = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    part = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    mount_holes(part, shoulder_x, shoulder_z, depth)
    bridge_bore(part, top, bridge_z, bore_y)
    return part


def mount_holes(part, pitch_half, height, depth):
    frame = s3d.Frame((0, depth / 2, height), normal=(0, 1, 0))
    s3d.hole(part, 8, on=s3d.grid(2, 1, 2 * pitch_half, on=frame), depth=25)


def bridge_bore(part, top, bottom, y):
    s3d.hole(part, 14, on=s3d.Frame((0, y, top)), depth=top - bottom)
    s3d.hole(part, 16.5, on=s3d.Frame((0, y, top)), depth=5)
    s3d.hole(part, 16.5, on=s3d.Frame((0, y, top - 6)), depth=7.29)
    s3d.hole(part, 19.37, on=s3d.Frame((0, y, 20.18)), depth=20.18 - bottom, csk=(22.24, 90))
    tool = s3d.at(s3d.box("back recess", 33, 35 / 2 - y - 1, 15), y=(y + 1 + 35 / 2) / 2, z=bottom)
    s3d.cut(part, tool)
