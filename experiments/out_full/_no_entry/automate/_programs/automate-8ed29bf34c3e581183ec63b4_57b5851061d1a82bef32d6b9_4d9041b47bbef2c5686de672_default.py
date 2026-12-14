import math
import sand3d as s3d


def keypad():
    main_keycap = main_keycap_body()
    panel_base = panel(main_keycap, "panel_base", x=-21.95, y=-14.1, z=11.21)
    upper_left_key = key(panel_base, "upper_left_key", x=-3.55, y=-33)
    lower_left_key = key(panel_base, "lower_left_key", x=-4, y=3, rx=-180, range=(-7.7, 11.2))
    lower_right_key = key(panel_base, "lower_right_key", x=7.99, y=3.37)
    upper_right_key = key(panel_base, "upper_right_key", x=8.45, y=-32.63)
    middle_right_key = key(panel_base, "middle_right_key", x=8.3, y=-20.63)
    middle_left_key = key(panel_base, "middle_left_key", x=-3.85, y=-9, z=-1.2, range=(-9, 9.9))
    return s3d.assembly(
        "keypad",
        main_keycap,
        panel_base,
        upper_left_key,
        lower_left_key,
        lower_right_key,
        upper_right_key,
        middle_right_key,
        middle_left_key,
    )


def panel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    panel_base = s3d.at(panel_base_body(f"{name}_panel_base"), on=frame)
    s3d.joint(f"{name}_slide", panel_base, frame, kind="prismatic", range=(-2, 2))
    return panel_base


def key(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-10.2, 8.7)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    keycap_body = s3d.at(key_body(f"{name}_key"), on=frame)
    s3d.joint(f"{name}_slide", keycap_body, frame, kind="prismatic", range=range)
    return keycap_body


def main_keycap_body():
    keycap_1 = s3d.transform(keycap("keycap_1"), x=-25.97, y=-13.6, z=8.16)
    return s3d.group("main_keycap", keycap_1)


def panel_base_body(name):
    panel_base_piece = s3d.transform(control_panel(f"{name}_piece"), x=21.95, y=14.12, z=-1.26)
    return s3d.group(name, panel_base_piece)


def key_body(name):
    key_piece = s3d.transform(keycap(f"{name}_piece"), y=0, z=-0.5, rx=90)
    return s3d.group(name, key_piece)


def keycap(name):
    return s3d.extrude(name, s3d.rect(8.04, 1.0), 6.1, both=True)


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
