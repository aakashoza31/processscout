import math
import sand3d as s3d


def bench_vise():
    fixed_base = fixed_base_body()
    moving_jaw_carriage = carriage(fixed_base, "moving_jaw_carriage", x=2.73, y=-63.5, z=41.3, ry=-90)
    locking_bolt = bolt(fixed_base, "locking_bolt", x=-291.6, y=-88.9, z=12.72, rx=90)
    return s3d.assembly("bench_vise", fixed_base, moving_jaw_carriage, locking_bolt)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_jaw_carriage = s3d.at(moving_jaw_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_jaw_carriage, frame, kind="prismatic", range=(0, 316.5))
    return moving_jaw_carriage


def bolt(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    locking_bolt = s3d.at(locking_bolt_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", locking_bolt, frame, kind="prismatic", range=(-169.7, 23.2))
    return locking_bolt


def fixed_base_body():
    piece = vise_base("fixed_base_vise_base")
    piece = s3d.transform(piece, x=-190, y=0, z=55.05)
    return s3d.group("fixed_base", piece)


def moving_jaw_carriage_body(name):
    movable_jaw_piece = s3d.transform(movable_jaw(f"{name}_movable_jaw"), x=22.89, y=63.5, z=0, ry=90)
    tommy_bar_piece = s3d.transform(tommy_bar(f"{name}_tommy_bar"), x=38.1, y=63.5, z=-301.62, ry=90)
    lead_screw_piece = s3d.transform(lead_screw(f"{name}_lead_screw"), x=38.1, y=63.5, z=-123.82, ry=90)
    return s3d.group(name, movable_jaw_piece, tommy_bar_piece, lead_screw_piece)


def locking_bolt_body(name):
    piece = s3d.transform(socket_head_screw(f"{name}_piece"), x=0, y=-3.18, z=-15.62, rx=-90)
    return s3d.group(name, piece)


def movable_jaw(name, w=57.15, d=127, h=85.09, t=12.7, boss_d=50.8, bore_d=25.4):
    bottom = -44.48
    top = bottom + h
    rear = -w / 2
    front = w / 2
    root = rear + t
    flange_bottom = bottom + t + 8.89
    flange_top = flange_bottom + t
    axis_z = top - boss_d / 2
    plate = s3d.at(
        s3d.extrude(name, s3d.rect(t, d), top - flange_bottom, both=True), x=rear + t / 2, z=(flange_bottom + top) / 2
    )
    frame = s3d.Frame((rear, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
    radius = boss_d / 2
    shoulder_y = 48.98
    crown_y = radius * math.cos(math.radians(30))
    crown_z = axis_z + radius / 2
    outline = s3d.poly(
        [
            (-d / 2, flange_bottom),
            (-d / 2, flange_top),
            (-shoulder_y, flange_top),
            (-crown_y, crown_z),
            s3d.arc(center=(0, axis_z), r=radius, start=150, end=30),
            (shoulder_y, flange_top),
            (d / 2, flange_top),
            (d / 2, flange_bottom),
            (bore_d / 2, flange_bottom),
            (bore_d / 2, bottom + t),
            (d / 4, bottom + t),
            (d / 4, bottom),
            (-d / 4, bottom),
            (-d / 4, bottom + t),
            (-bore_d / 2, bottom + t),
            (-bore_d / 2, flange_bottom),
        ]
    )
    web = s3d.extrude("web", outline, w, on=frame)
    s3d.join(plate, web)
    drill_jaw(plate, front, root, axis_z, bore_d, t)
    return plate


def drill_jaw(ob, front, root, axis_z, bore_d, t):
    s3d.hole(ob, bore_d, on=s3d.Frame((front, 0, axis_z), normal=(1, 0, 0)), depth=front - root)
    s3d.hole(ob, t * 0.8, on=s3d.Frame(((front + root) / 2, 0, axis_z + bore_d), normal=(0, 0, 1)), depth=bore_d)


def tommy_bar(name, w=76.2, length=172.72, h=34.37):
    bar = s3d.extrude(name, s3d.circle(31.75), 31.75, both=True)
    bar = s3d.at(bar, x=22.23, ry=90)
    rod = s3d.extrude("rod", s3d.circle(8.89), 51.82, both=True)
    rod = s3d.at(rod, x=22.23, rx=90)
    rods = s3d.at(rod, on=s3d.grid(1, 2, 0, 82.3))
    balls = s3d.at(s3d.sphere("ball", 20.32), x=22.23, y=76.2, z=-10.16)
    ball_pair = s3d.transform(s3d.copy(balls), mirror="y")
    stem = s3d.extrude("stem", s3d.circle(12.7), 44.45, both=True)
    stem = s3d.at(stem, x=-15.87, ry=90)
    s3d.join(bar, rods, balls, ball_pair, stem)
    return bar


def vise_base(name, w=304.8, d=203.2, h=103.69, unit=25.4, ear_t=9.53):
    bottom = -h / 2
    rail = s3d.at(s3d.extrude(name, s3d.rect(w, unit * 2), unit * 1.5), y=unit * 1.5, z=bottom)
    rail = rail_rebate(rail, w, unit, bottom)
    other = s3d.transform(s3d.copy(rail), mirror="y")
    s3d.join(rail, other)
    rear = rear_wall(w, unit, bottom)
    front = s3d.at(s3d.extrude("crosspiece", s3d.rect(unit * 1.5, unit * 5), unit * 2), x=w / 2 - unit * 0.75, z=bottom)
    arch = screw_support(w, unit, bottom)
    s3d.join(front, arch)
    front = front_passage(front, w, unit, bottom)
    s3d.join(rail, rear, front)
    rail = screw_bore(rail, w, unit, bottom)
    ear = mounting_ear(w, d, unit, bottom, ear_t)
    s3d.join(rail, ear, s3d.transform(s3d.copy(ear), mirror="y"))
    return rail


def rail_rebate(ob, length, unit, bottom):
    tool = s3d.at(
        s3d.extrude("groove", s3d.rect(length, unit * 0.75), unit * 0.5), y=unit * 0.875, z=bottom + unit * 0.65
    )
    return s3d.cut(ob, tool)


def front_passage(ob, w, u, bottom):
    stem = s3d.at(s3d.extrude("passage", s3d.rect(u * 1.5, u), u * 1.5), x=w / 2 - u * 0.75, z=bottom)
    cross = s3d.at(s3d.extrude("undercut", s3d.rect(u * 1.5, u * 2.5), u / 2), x=w / 2 - u * 0.75, z=bottom + u * 0.65)
    return s3d.cut(ob, stem, cross)


def rear_wall(w, u, bottom):
    profile = s3d.poly(
        [
            (-w / 2, bottom),
            (-w / 2 + u * 1.25, bottom),
            (-w / 2 + u * 1.25, bottom + u * 4),
            (-w / 2 + u * 0.75, bottom + u * 4),
            (-w / 2, bottom + u * 3.25),
        ]
    )
    return s3d.at(s3d.extrude("fixed_jaw", profile, u * 5, both=True), rx=90)


def screw_support(w, u, bottom):
    centre = bottom + u * 3
    side_y = u * math.cos(math.radians(30))
    side_z = centre + u / 2
    profile = s3d.poly(
        [
            (-u * 2, bottom + u * 2),
            (-side_y, side_z),
            s3d.arc(center=(0, centre), r=u, start=150, end=30),
            (u * 2, bottom + u * 2),
        ]
    )
    return s3d.extrude(
        "screw_bracket", profile, u * 1.4, both=True, on=s3d.Frame((w / 2 - u * 0.8, 0, 0), normal=(1, 0, 0))
    )


def screw_bore(ob, w, u, bottom):
    return s3d.hole(ob, u, on=s3d.Frame((w / 2, 0, bottom + u * 3), normal=(1, 0, 0)), depth=u * 1.5)


def mounting_ear(w, d, u, bottom, t):
    ear = s3d.at(s3d.extrude("mounting_lug", s3d.slot(u * 2, u), t), x=-w / 2 + u * 2, y=d / 2 - u, z=bottom, rz=90)
    return s3d.pocket(
        ear,
        s3d.slot(u * 0.75, u / 4),
        on=s3d.Frame((-w / 2 + u * 2, d / 2 - u * 0.75, bottom + t)).turn(rz=90),
        depth=t,
    )


def socket_head_screw(
    name,
    shaft_d=6.35,
    shaft_l=11.94,
    head_d=9.525,
    head_l=6.35,
    tip_d=4.83,
    rim_r=0.51,
    socket_flat=4.76,
    socket_depth=4.825,
):
    top = (shaft_l + (shaft_d - tip_d) / 2 + head_l) / 2
    shoulder = top - head_l
    bottom = -top
    shaft = s3d.at(s3d.cylinder(name, shaft_d, shoulder - bottom), z=bottom)
    shaft = s3d.chamfer(shaft, (shaft_d - tip_d) / 2, edges="bottom", angle=45)
    head = rounded_head(head_d, head_l, rim_r)
    head = s3d.at(head, z=shoulder)
    screw = s3d.join(shaft, head)
    socket_recess(screw, socket_flat, socket_depth)
    return screw


def rounded_head(d, h, r):
    head = s3d.cylinder("head", d, h)
    return s3d.fillet(head, r, edges="top bottom")


def socket_recess(ob, flat, depth):
    profile = s3d.polygon(6, flat / math.cos(math.radians(30)))
    return s3d.pocket(ob, profile, depth=depth, on=ob.face("top").turn(rz=90))


def lead_screw(name, length=279.4, diameter=25.4, root_d=20.32, pitch=4.19, groove_width=1.27, bore_d=12.7):
    shaft = s3d.transform(s3d.extrude("shaft", s3d.circle(diameter), length, both=True), ry=90)
    return shaft
