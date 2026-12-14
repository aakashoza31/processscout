import sand3d as s3d
import math


def steering_bar_mount():
    fixed_bracket = fixed_bracket_body()
    rotating_crossbar = steering_bar(fixed_bracket, "rotating_crossbar", z=90)
    return s3d.assembly("steering_bar_mount", fixed_bracket, rotating_crossbar)


def steering_bar(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_crossbar = s3d.at(rotating_crossbar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_crossbar, frame, kind="continuous")
    return rotating_crossbar


def fixed_bracket_body():
    sleeve_piece = s3d.transform(sleeve("fixed_bracket_sleeve"), z=30.5)
    steering_bracket_piece = s3d.transform(steering_bracket("fixed_bracket_steering_bracket"), z=30)
    return s3d.group("fixed_bracket", sleeve_piece, steering_bracket_piece)


def rotating_crossbar_body(name):
    piece = s3d.transform(perforated_crossbar(f"{name}_piece"), z=-15)
    return s3d.group(name, piece)


def sleeve(name):
    ob = s3d.extrude(name, s3d.circle(20.0), 41.0, both=True)
    s3d.hole(ob, 12.0)
    return s3d.at(ob)


def steering_bracket(
    name,
    w=92,
    d=56,
    h=60,
    t=8,
    wall_h=36,
    bore=24,
    counter=32,
    counter_depth=10,
    hole_d=6.4,
    bolt_pitch=72,
    row_pitch=30,
    pattern_x=-1,
    pattern_y=-4,
    wall_hole_drop=9,
):
    base = s3d.at(s3d.extrude(name, rounded_top(w, d, t), t), rz=180, z=-h / 2)
    wall = s3d.at(s3d.extrude("upright", rounded_top(w, wall_h, t), t), rx=90, y=d / 2, z=-h / 2 + wall_h / 2)
    hub = s3d.at(s3d.cylinder("hub", d, h - t), z=-h / 2 + t)
    shoulders = s3d.at(s3d.box("shoulders", d, d / 2, wall_h - t), y=d / 4, z=-h / 2 + t)
    base = s3d.join(base, wall, hub, shoulders)
    base = stepped_bore(base, bore, counter, counter_depth, h)
    base = base_bolts(base, hole_d, bolt_pitch, row_pitch, pattern_x, pattern_y, h, t)
    base = wall_bolts(base, hole_d, w, d, h, wall_h, t, wall_hole_drop)
    return base


def rounded_top(w, h, r):
    return s3d.poly(
        [
            (-w / 2, -h / 2),
            (w / 2, -h / 2),
            (w / 2, h / 2 - r),
            s3d.arc(center=(w / 2 - r, h / 2 - r), r=r, start=0, end=90),
            (-w / 2 + r, h / 2),
            s3d.arc(center=(-w / 2 + r, h / 2 - r), r=r, start=90, end=180),
        ]
    )


def stepped_bore(ob, bore, counter, depth, h):
    ob = s3d.hole(ob, bore, on=s3d.Frame((0, 0, h / 2)), cbore=(counter, depth))
    return s3d.hole(ob, counter, depth=depth, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)))


def base_bolts(ob, d, px, py, x, y, h, t):
    return s3d.hole(ob, d, on=s3d.grid(2, 2, px, py, on=s3d.Frame((x, y, -h / 2 + t))), depth=t)


def wall_bolts(ob, d, w, depth, h, wall_h, t, drop):
    frame = s3d.Frame((0, depth / 2, -h / 2 + wall_h - drop), normal=(0, 1, 0))
    return s3d.hole(ob, d, on=s3d.grid(2, 1, w - 2 * (t + 1), on=frame), depth=t)


def perforated_crossbar(
    name, length=198, width=48, thickness=30, hole_d=6.4, boss_d=48, corner_r=9, socket_flats=18.88
):
    plate_t = thickness / 3
    bottom = -thickness / 2
    shoulder = thickness / 2 - plate_t
    plate = s3d.at(s3d.extrude(name, s3d.rect(length, width, r=corner_r), plate_t), z=shoulder)
    boss = s3d.at(s3d.cylinder("boss", boss_d, thickness - plate_t), z=bottom)
    plate = s3d.join(plate, boss)
    plate = add_ribs(plate, length, boss_d, plate_t, bottom, shoulder)
    plate = drilling(plate, length, width, plate_t, hole_d, corner_r, thickness / 2)
    plate = s3d.hole(plate, boss_d / 4, on=(0, 0, thickness / 2))
    plate = s3d.pocket(
        plate,
        s3d.polygon(6, socket_flats / math.cos(math.radians(30))),
        depth=plate_t * 0.8,
        on=plate.face("top"),
    )
    return plate


def add_ribs(ob, length, boss_d, rib_width, bottom, shoulder):
    profile = s3d.poly([(0, bottom), (boss_d / 2, bottom), (length / 2, shoulder), (0, shoulder)])
    rib = s3d.extrude("rib", profile, rib_width, both=True)
    rib = s3d.at(rib, rx=90)
    twin = s3d.transform(s3d.copy(rib), mirror="x")
    return s3d.join(ob, rib, twin)


def drilling(ob, length, width, t, d, r, top):
    pitch = (length - 2 * r) / 6
    left = s3d.Frame((-2 * pitch, 0, top))
    right = s3d.Frame((2 * pitch, 0, top))
    ob = s3d.hole(ob, d, on=s3d.grid(3, 2, pitch, width - 2 * r, on=left), depth=t)
    return s3d.hole(ob, d, on=s3d.grid(3, 2, pitch, width - 2 * r, on=right), depth=t)
