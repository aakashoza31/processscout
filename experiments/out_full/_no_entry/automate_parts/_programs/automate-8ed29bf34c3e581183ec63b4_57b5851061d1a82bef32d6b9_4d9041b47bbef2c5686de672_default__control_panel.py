import math

import sand3d as s3d


def control_panel_alone():
    b0 = control_panel_body()
    return s3d.assembly("control_panel_alone", b0)


def control_panel_body():
    return s3d.group(
        "control_panel_body",
        s3d.transform(control_panel("control_panel"), x=0, y=0, z=9.98, rx=0, ry=0, rz=0),
    )


def control_panel(
    name,
    w=75,
    d=110,
    h=19.96,
    thickness=10,
    bend_y=22.31,
    slope=15,
    button_w=7,
    button_d=6,
    button_h=1.2,
    pitch_x=11,
    pitch_y=12,
):
    low = -h / 2
    top = low + thickness
    rise = math.tan(math.radians(slope))
    front = -d / 2
    rear = d / 2
    knee = bend_y - thickness * math.tan(math.radians(slope / 2))
    outline = s3d.poly(
        [
            (front, low),
            (bend_y, low),
            (rear, low + (rear - bend_y) * rise),
            (rear, h / 2),
            (knee, top),
            (front, top),
        ]
    )
    panel = s3d.extrude(name, outline, w, both=True)
    panel = s3d.at(panel, rx=90, rz=90)
    add_keypad(panel, button_w, button_d, button_h, pitch_x, pitch_y, front, top)
    display_recess(panel, w, rear, h, slope)
    return panel


def add_keypad(panel, width, depth, height, px, py, front, top):
    keys = s3d.extrude("keys", s3d.rect(width, depth), height)
    keys = s3d.at(keys, on=s3d.grid(5, 4, px, py).move(y=front + py * 2, z=top))
    s3d.join(panel, keys)


def display_recess(panel, width, rear, height, slope):
    frame = s3d.Frame(
        (0, rear - 17, height / 2 - 17 * math.tan(math.radians(slope))),
        normal=(0, -math.sin(math.radians(slope)), math.cos(math.radians(slope))),
    )
    s3d.pocket(panel, s3d.rect(width - 10, 15, r=1), depth=1.5, on=frame)
