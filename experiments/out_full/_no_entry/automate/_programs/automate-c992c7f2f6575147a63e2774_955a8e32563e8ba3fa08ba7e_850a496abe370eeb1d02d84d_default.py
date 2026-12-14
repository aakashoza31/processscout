import math
import sand3d as s3d


def five_channel_dispenser():
    containers = containers_body()
    plunger_carriage = plunger(containers, "plunger_carriage", x=42.45, y=-4.59, z=2.99)
    return s3d.assembly("five_channel_dispenser", containers, plunger_carriage)


def plunger(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    plunger_carriage = s3d.at(plunger_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", plunger_carriage, frame, kind="prismatic", range=(-3, 0))
    return plunger_carriage


def containers_body():
    knurled_cap_1 = s3d.transform(knurled_cap("knurled_cap_1"), x=21.2, y=-4.59, z=51.99, rx=180, ry=0, rz=90)
    plunger_stem_1 = s3d.transform(plunger_stem("plunger_stem_1"), x=21.2, y=-4.59, z=25.49, rx=0, ry=0, rz=0)
    plunger_stem_2 = s3d.transform(plunger_stem("plunger_stem_2"), x=-0.05, y=-4.59, z=25.49, rx=0, ry=0, rz=0)
    knurled_cap_2 = s3d.transform(knurled_cap("knurled_cap_2"), x=-21.3, y=-4.59, z=51.99, rx=180, ry=0, rz=90)
    limit_switch_1 = s3d.transform(limit_switch("limit_switch_1"), x=21.18, y=6.05, z=24.5, rx=0, ry=90, rz=-90)
    limit_switch_2 = s3d.transform(limit_switch("limit_switch_2"), x=-42.57, y=6.05, z=24.5, rx=0, ry=90, rz=-90)
    limit_switch_3 = s3d.transform(limit_switch("limit_switch_3"), x=42.43, y=6.05, z=24.5, rx=0, ry=90, rz=-90)
    dispenser_housing_piece = s3d.transform(
        dispenser_housing("dispenser_housing"), x=-0.35, y=-1.16, z=21.49, rx=0, ry=0, rz=0
    )
    plunger_stem_3 = s3d.transform(plunger_stem("plunger_stem_3"), x=-42.55, y=-4.59, z=25.49, rx=0, ry=0, rz=0)
    knurled_cap_4 = s3d.transform(knurled_cap("knurled_cap_4"), x=-0.05, y=-4.59, z=51.99, rx=180, ry=0, rz=90)
    limit_switch_4 = s3d.transform(limit_switch("limit_switch_4"), x=-0.07, y=6.05, z=24.5, rx=0, ry=90, rz=-90)
    knurled_cap_5 = s3d.transform(knurled_cap("knurled_cap_5"), x=-42.55, y=-4.59, z=51.99, rx=180, ry=0, rz=90)
    limit_switch_5 = s3d.transform(limit_switch("limit_switch_5"), x=-21.32, y=6.05, z=24.5, rx=0, ry=90, rz=-90)
    plunger_stem_5 = s3d.transform(plunger_stem("plunger_stem_5"), x=-21.3, y=-4.59, z=25.49, rx=0, ry=0, rz=0)
    return s3d.group(
        "containers_body",
        knurled_cap_1,
        plunger_stem_1,
        plunger_stem_2,
        knurled_cap_2,
        limit_switch_1,
        limit_switch_2,
        limit_switch_3,
        dispenser_housing_piece,
        plunger_stem_3,
        knurled_cap_4,
        limit_switch_4,
        knurled_cap_5,
        limit_switch_5,
        plunger_stem_5,
    )


def plunger_carriage_body(name):
    cap = s3d.transform(knurled_cap(f"{name}_knurled_cap"), x=0, y=0, z=49, rx=180, ry=0, rz=90)
    stem = s3d.transform(plunger_stem(f"{name}_plunger_stem"), x=0, y=0, z=22.5, rx=0, ry=0, rz=0)
    return s3d.group(name, cap, stem)


def knurled_cap(name, d=20, h=8, flute_d=0.5, flute_r=10, bevel=0.06):
    body = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.chamfer(body, bevel, edges="top bottom", angle=45)
    s3d.hole(body, flute_d, depth=5.04, on=s3d.ring(18, flute_r, start=-70, angle=140))
    s3d.hole(body, flute_d, depth=5.04, on=s3d.ring(12, flute_r, start=0, angle=130))
    return body


def plunger_stem(name):
    return s3d.at(s3d.extrude(name, s3d.circle(16.0), 45.0, both=True))


def limit_switch(
    name,
    w=21.59,
    d=6.35,
    h=18.57,
    case_right=9.015,
    bottom=-6.08,
    top=4.53,
    step=0.71,
    corner=0.76,
    tab_pitch=7.49,
    tab_t=0.51,
    tab_d=3.81,
    bore=2.41,
    strip=0.305,
):
    left = -w / 2
    shoulder = -1.905
    outline = s3d.poly(
        [
            (left, bottom),
            (case_right, bottom),
            (case_right, top - step - corner),
            s3d.arc(center=(case_right - corner, top - step - corner), r=corner, start=0, end=90),
            (shoulder + step, top - step),
            (shoulder, top),
            (left + corner, top),
            s3d.arc(center=(left + corner, top - corner), r=corner, start=90, end=180),
        ]
    )
    ob = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    ob = mounting_bores(ob, d, bore)
    terminal = s3d.extrude("terminal", s3d.rect(tab_t, tab_d), h / 2 + bottom)
    s3d.hole(terminal, 1.52, on=s3d.Frame((-tab_t / 2, 0, h / 2 - 7.76), normal=(-1, 0, 0)), depth=tab_t)
    tabs = s3d.at(terminal, on=s3d.grid(3, 1, tab_pitch).move(x=-0.875, z=-h / 2))
    s3d.join(ob, tabs)
    plunger = s3d.at(s3d.extrude("plunger", s3d.rect(1.27, tab_d), 1.02), x=-4.064, z=top)
    s3d.join(ob, plunger)
    return s3d.join(ob, lever_strip(tab_d, strip, top))


def mounting_bores(ob, depth, diameter):
    s3d.hole(ob, diameter, on=s3d.Frame((3.84, -depth / 2, -3.23), normal=(0, -1, 0)), depth=depth)
    s3d.pocket(
        ob,
        s3d.slot(diameter + 0.25, diameter),
        on=s3d.Frame((-5.665, -depth / 2, -3.23), normal=(0, -1, 0)),
        depth=depth,
    )
    return ob


def lever_strip(width, t, base):
    x = -7.49
    z = 5.04
    r = 0.51
    cx = 7.78
    cz = 7.76
    outer = 0.813
    tipx = 9.54
    tipz = 8.01
    tipr = 1.27
    profile = s3d.poly(
        [
            (x - r, base),
            (x - r, z),
            s3d.arc(center=(x, z), r=r, start=180, end=96),
            (cx, cz - outer),
            s3d.arc(center=(cx, cz), r=outer, start=270, end=360),
            (cx + outer, tipz),
            s3d.arc(center=(tipx, tipz), r=tipr - t, start=180, end=10),
            (tipx + tipr, tipz),
            s3d.arc(center=(tipx, tipz), r=tipr, start=0, end=180),
            (cx + outer - t, cz),
            s3d.arc(center=(cx, cz), r=outer - t, start=0, end=-90),
            (x, z + r - t),
            s3d.arc(center=(x, z), r=r - t, start=90, end=180),
            (x - r + t, base),
        ]
    )
    return s3d.at(s3d.extrude("lever", profile, width, both=True), rx=90)


def dispenser_housing(
    name,
    length=105,
    depth=26.27,
    height=43,
    bore_d=16.4,
    pitch=21.4,
    outer_d=19.4,
    floor=3,
    wall_depth=11.7,
    window_w=6.3,
    window_h=14,
    slot_w=2.8,
    slot_h=18,
    tab_w=4,
    window_top=12.5,
    rear_center=6,
    pin_d=1.5,
    pin_pitch=7,
):
    cy = -depth / 2 + outer_d / 2
    front = cy + wall_depth
    body = s3d.at(s3d.extrude(name, s3d.rect(length, wall_depth), height, both=True), y=cy + wall_depth / 2)
    lobes = s3d.at(s3d.extrude("cups", s3d.circle(outer_d), height, both=True), on=s3d.grid(5, 1, pitch), y=cy)
    body = s3d.join(body, lobes)
    body = s3d.hole(body, bore_d, depth=height - floor, on=s3d.grid(5, 1, pitch, on=s3d.Frame((0, cy, height / 2))))
    body = wall_windows(body, pitch, cy, front, window_w, window_h, slot_w, slot_h, window_top, rear_center, outer_d)
    tab_depth = depth / 2 - front
    tab = s3d.extrude("tab", s3d.rect(tab_w, tab_depth), window_h, both=True)
    tab = s3d.at(tab, x=(window_w + tab_w) / 2, y=front + tab_depth / 2, z=window_top - window_h / 2)
    tab = tab_holes(tab, tab_w, pin_d, pin_pitch)
    tabs = s3d.at(tab, on=s3d.grid(5, 1, pitch))
    return s3d.join(body, tabs)


def wall_windows(body, pitch, cy, front, window_w, window_h, slot_w, slot_h, window_top, rear_center, outer_d):
    window = s3d.extrude("front_windows", s3d.rect(window_w, outer_d), window_h, both=True)
    window = s3d.at(window, on=s3d.grid(5, 1, pitch), y=front, z=window_top - window_h / 2)
    body = s3d.cut(body, window)
    rear = s3d.extrude("rear_slots", s3d.slot(slot_h, slot_w), outer_d)
    rear = s3d.at(rear, rx=90, ry=90, on=s3d.grid(5, 1, pitch), y=cy, z=rear_center)
    return s3d.cut(body, rear)


def tab_holes(tab, tab_w, pin_d, pin_pitch):
    face = s3d.bbox(tab, "+X")
    return s3d.hole(tab, pin_d, on=s3d.grid(1, 2, 0, pin_pitch, on=face))
