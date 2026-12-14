import math
import sand3d as s3d


def framed_panel():
    panel = panel_body()
    frame = spinning_frame(panel, "frame", x=0.01, y=7.61, z=685.78, ry=90)
    return s3d.assembly("framed_panel", panel, frame, panel=panel, frame=frame)


def spinning_frame(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame_frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame = s3d.at(frame_body(f"{name}_body"), on=frame_frame)
    s3d.joint(f"{name}_spin", frame, frame_frame, kind="continuous")
    return frame


def panel_body():
    a_backing_panel = s3d.transform(backing_panel("panel_backing_panel"), x=0.01, y=-5.09, z=342.88, rx=0, ry=0, rz=0)
    return s3d.group("panel", a_backing_panel)


def frame_body(name):
    piece = s3d.transform(part_a(f"{name}_piece"), x=342.9, y=5.08, z=0, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def part_a(name, width=1016, height=685.8, thickness=10.16, border=22.86):
    face = s3d.Frame(normal=(0, -1, 0), up=(0, 0, 1))
    outer = s3d.extrude(name, s3d.rect(width, height), thickness, both=True, on=face)
    opening = s3d.extrude(
        "opening", s3d.rect(width - 2 * border, height - 2 * border), thickness + 2, both=True, on=face
    )
    return s3d.cut(outer, opening)


def backing_panel(name):
    return s3d.extrude(name, s3d.rect(1016.0, 25.4), 685.8, both=True)
