import math
import sand3d as s3d


def framed_panel():
    panel_carrier = panel_carrier_body()
    frame_carriage = carriage(panel_carrier, "frame_carriage", x=48.91, y=-82.48, z=26.99, ry=90)
    return s3d.assembly("framed_panel", panel_carrier, frame_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_carriage = s3d.at(frame_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", frame_carriage, frame, kind="prismatic", range=(-0.2, 0))
    return frame_carriage


def panel_carrier_body():
    board_piece = s3d.transform(board_panel("panel_carrier_board_panel"), x=-1.09, y=0.02, z=26.99, rx=90, ry=0, rz=90)
    return s3d.group("panel_carrier", board_piece)


def frame_carriage_body(name):
    piece = s3d.transform(box(f"{name}_piece"), x=12, y=82.5, z=-48.77, rx=180, ry=0, rz=90)
    return s3d.group(name, piece)


def board_panel(name):
    return s3d.extrude(name, s3d.rect(165.0, 1.2), 100.0, both=True)


def box(name, w=169, depth=30, h=102, t=4):
    back = s3d.at(s3d.extrude(name, s3d.rect(w, t), h, both=True), y=(depth - t) / 2)
    ends = s3d.at(
        s3d.extrude("returns", s3d.rect(t, depth - t), h, both=True),
        on=s3d.grid(2, 1, w - t),
        y=-t / 2,
    )
    floor = s3d.at(s3d.extrude("floor", s3d.rect(w, depth - t), t), y=-t / 2, z=-h / 2)
    back = s3d.join(back, ends, floor)
    return retaining_groove(back, w, depth, h, t)


def retaining_groove(part, w, depth, h, t):
    tool = s3d.at(
        s3d.extrude("groove", s3d.rect(w - t, t / 2), h - t / 2),
        y=-depth / 2 + t - t / 4,
        z=-h / 2 + t / 2,
    )
    return s3d.cut(part, tool)
