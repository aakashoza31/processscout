import math
import sand3d as s3d


def part_a_assembly():
    frame_ = frame_body()
    hinged_panel = spinning_panel(frame_, "hinged_panel", x=-74, y=-0.03, z=154, rx=90)
    return s3d.assembly("part_a_assembly", frame_, hinged_panel)


def spinning_panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel = s3d.at(hinged_panel_body(f"{name}_panel"), on=frame)
    s3d.joint(f"{name}_spin", panel, frame, kind="continuous")
    return panel


def frame_body():
    panel_1 = s3d.transform(panel("panel_1"), x=74, y=-0.03, z=80)
    panel_3 = s3d.transform(panel("panel_3"), x=0, y=-0.03, z=6, ry=90, rz=180)
    panel_4 = s3d.transform(panel("panel_4"), x=-74, y=-0.03, z=80)
    return s3d.group("frame", panel_1, panel_3, panel_4)


def hinged_panel_body(name):
    piece = s3d.transform(panel(f"{name}_piece"), x=74, ry=0, rx=90, rz=90)
    return s3d.group(name, piece)


def panel(name, thickness=10, width=80, height=160):
    half_w = width / 2
    half_h = height / 2
    shoulder = height * 0.875 / 2
    outline = [
        (-half_h, -half_w),
        (half_h, -half_w),
        (half_h, 0),
        (shoulder, 0),
        (shoulder, half_w),
        (-shoulder, half_w),
        (-shoulder, 0),
        (-half_h, 0),
    ]
    plate = s3d.extrude(name, s3d.poly(outline), thickness, both=True)
    return s3d.at(plate, ry=90)
