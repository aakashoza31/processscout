import math
import sand3d as s3d


def sliding_latch_case():
    case_structure = case_structure_body()
    front_lock = latch(case_structure, "front_lock", x=7.54, y=-13.4)
    middle_slider = slider(case_structure, "middle_slider", x=7.54, y=-2.9)
    rear_slider = slider(case_structure, "rear_slider", x=7.54, y=7.6)
    return s3d.assembly("sliding_latch_case", case_structure, front_lock, middle_slider, rear_slider)


def latch(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    front_lock = s3d.at(front_lock_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", front_lock, frame, kind="prismatic", range=(0, 9.5))
    return front_lock


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    slider_body_ob = s3d.at(slider_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", slider_body_ob, frame, kind="prismatic", range=(0, 9.5))
    return slider_body_ob


def case_structure_body():
    latch_bar_piece = s3d.transform(latch_bar("case_structure_latch_bar"), x=7.54, y=-2.9, z=3.5, rz=90)
    upper_tray_piece = s3d.transform(upper_tray("case_structure_upper_tray"), x=0.02, y=0.02, z=11.15, rx=180, rz=180)
    lower_tray_piece = s3d.transform(lower_tray("case_structure_lower_tray"), x=0.02, y=-5.9, z=4)
    return s3d.group("case_structure", latch_bar_piece, upper_tray_piece, lower_tray_piece)


def front_lock_body(name):
    front_lock_piece = s3d.transform(rod(f"{name}_piece", 5, 5.5), z=2.75)
    return s3d.group(name, front_lock_piece)


def slider_body(name):
    slider_piece = s3d.transform(rod(f"{name}_piece", 5, 5.5), z=2.75)
    return s3d.group(name, slider_piece)


def rod(name, d=5, length=5.5):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True))


def latch_bar(name, length=30, width=7.8, thickness=4):
    bar = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(bar, 5, on=[(-10.5, 0), (0, 0)])
    s3d.hole(bar, 2, on=(-5.25, 0))
    s3d.hole(bar, 2, on=(5.25, 0))
    s3d.hole(bar, 5, on=(10.5, 0))
    return bar


def upper_tray(
    name,
    w=33.5,
    length=59.85,
    h=7.7,
    tray_length=48,
    wall=1.5,
    floor=1.9,
    corner=3,
    loop_d=18,
    loop_bore=12.8,
    loop_y=20.18,
    bore_y=20.89,
    rim_radius=1,
    screw_d=2.5,
    screw_inset=14.5,
    relief_d=12,
    relief_inset=7.5,
):
    tray_start = -length / 2
    tray_end = tray_start + tray_length
    tray_y = (tray_start + tray_end) / 2
    tray = s3d.at(s3d.extrude(name, s3d.rect(w, tray_length, r=corner), h, both=True), y=tray_y)
    s3d.pocket(tray, s3d.rect(w - 2 * wall, tray_length - 2 * wall), depth=h - floor, on=s3d.Frame((0, tray_y, h / 2)))
    add_loop(tray, loop_d, loop_bore, h, loop_y, bore_y, tray_end, -h / 2, rim_radius)
    add_floor_hole(tray, screw_d, tray_start + screw_inset, -h / 2, rim_radius)
    add_relief(tray, relief_d, w - 2 * wall, tray_start + relief_inset, h / 2)
    return tray


def add_loop(tray, diameter, bore, height, y, inner_y, end, z, radius):
    loop = s3d.at(s3d.cylinder("loop", diameter, height), y=y, z=z)
    s3d.hole(loop, bore, on=(0, inner_y))
    s3d.fillet(loop, radius, edges="top bottom")
    loop = s3d.split(loop, s3d.Frame((0, end, 0), normal=(0, 1, 0)), keep="above")
    s3d.join(tray, loop)


def add_floor_hole(tray, diameter, y, z, chamfer):
    s3d.hole(tray, diameter, on=s3d.Frame((0, y, z), normal=(0, 0, -1)), csk=(diameter + 2 * chamfer, 90))


def add_relief(tray, diameter, length, y, z):
    s3d.hole(tray, diameter, on=s3d.Frame((-length / 2, y, z), normal=(-1, 0, 0)), depth=length)


def lower_tray(name, w=33.5, d=48, h=7.4, wall=1.5, floor=1.2, pitch=10.5, hole_d=7.6, boss_d=3.5, rim=0.4):
    tray = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=wall * 2), h - rim), z=-h / 2)
    tray = tray_cavity(tray, w, d, h, wall, floor)
    lip = s3d.at(s3d.extrude("rim", s3d.rect(w, d, r=wall * 2), rim), z=h / 2 - rim)
    lip = s3d.pocket(lip, s3d.rect(w - 1, d - 1, r=wall * 2 - 0.5))
    tray = s3d.join(tray, lip)
    tray = drain_pattern(tray, hole_d, pitch, 7.51, 3, h)
    boss = s3d.at(s3d.cylinder("boss", boss_d, 4.65), y=-9.5, z=-h / 2 + floor)
    tray = s3d.join(tray, boss)
    tray = s3d.hole(tray, 2.5, on=(0, -9.5))
    pins = s3d.at(s3d.cylinder("pin", wall, 4), on=s3d.grid(1, 2, py=pitch).move(x=7.51, y=3), z=-h / 2 + floor)
    tray = s3d.join(tray, pins)
    tray = s3d.hole(tray, 3, on=s3d.Frame((0, 20, -h / 2), (0, 0, -1)), csk=(5, 90))
    return tray


def tray_cavity(ob, w, d, h, wall, floor):
    a = w / 2 - wall
    b = a - 0.5
    end = d / 2 - wall
    step = -8
    outline = s3d.poly([(-a, -end), (a, -end), (a, step), (b, step), (b, end), (-b, end), (-b, step), (-a, step)])
    tool = s3d.at(s3d.extrude("cavity", outline, h), z=-h / 2 + floor)
    return s3d.cut(ob, tool)


def drain_pattern(ob, diameter, pitch, x, y, height):
    base = s3d.Frame((x, y, -height / 2), (0, 0, -1))
    return s3d.hole(ob, diameter, on=s3d.grid(1, 3, py=pitch, on=base), csk=(10, 90))
