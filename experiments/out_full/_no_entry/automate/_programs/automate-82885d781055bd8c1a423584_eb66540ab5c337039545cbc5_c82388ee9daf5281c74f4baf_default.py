import math
import sand3d as s3d


def dump_truck():
    truck_chassis = truck_chassis_body()
    dump_bed_carriage = carriage(truck_chassis, "dump_bed_carriage", x=50.99, y=0.02, z=34.38, rx=-90)
    front_left_wheel = wheel(truck_chassis, "front_left_wheel", x=-29.03, y=-29.98, z=29.38, rx=-90, piece_rz=-90.83)
    front_right_wheel = wheel(truck_chassis, "front_right_wheel", x=40.99, y=-29.98, z=29.38, rx=-90, ry=-7.21)
    rear_left_wheel = wheel(truck_chassis, "rear_left_wheel", x=-29.03, y=30.02, z=29.38, rx=90, piece_rz=84.12)
    rear_right_wheel = wheel(truck_chassis, "rear_right_wheel", x=40.99, y=30.02, z=29.38, rx=90, ry=28.51)
    return s3d.assembly(
        "dump_truck",
        truck_chassis,
        dump_bed_carriage,
        front_left_wheel,
        front_right_wheel,
        rear_left_wheel,
        rear_right_wheel,
    )


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(dump_bed_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_rz=90):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(wheel_body(name, rz=piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def truck_chassis_body():
    a = s3d.transform(part_b("truck_chassis_part_b"), x=0.98, y=0.02, z=29.38)
    b = s3d.transform(truck_cab("truck_chassis_truck_cab"), x=-61.53, y=0.02, z=66.35)
    c = s3d.transform(block("truck_chassis_bumper_bar", sx=3, sy=40, sz=8.63), x=-75.53, y=0.02, z=64.52)
    d = s3d.transform(block("truck_chassis_side_mirror_1", sx=19, sy=3, sz=14), x=-62.03, y=-28.98, z=62.38)
    e = s3d.transform(slotted_grille("truck_chassis_slotted_grille"), x=-95.53, y=0.02, z=44.52)
    f = s3d.transform(block("truck_chassis_side_mirror_2", sx=19, sy=3, sz=14), x=-42.03, y=29.02, z=62.38)
    return s3d.group("truck_chassis", a, b, c, d, e, f)


def dump_bed_carriage_body(name):
    piece = s3d.transform(dump_bed(f"{name}_piece"), x=-2.07, y=-41.86, z=0, rx=-90, rz=-128.61)
    return s3d.group(name, piece)


def wheel_body(name, rz=90):
    piece = s3d.transform(truck_wheel(f"{name}_piece"), x=0, y=0, z=-5, ry=90, rz=rz)
    return s3d.group(name, piece)


def dump_bed(name, w=90, d=70, h=51, wall=5, floor=10, groove=2.5):
    low = -h / 2 + 1
    rim = h / 2 - wall
    ob = s3d.at(s3d.extrude(name, s3d.rect(w - 2 * wall, d - 2 * wall, r=groove), rim - low), z=low)
    s3d.fillet(ob, wall, edges="bottom")
    cavity = s3d.at(s3d.extrude("inside", s3d.rect(w - 4 * wall, d - 4 * wall), h), z=low + floor)
    s3d.cut(ob, cavity)
    tail = s3d.at(s3d.box("tail opening", wall * 2, d - 4 * wall, h), x=-(w / 2 - wall), z=low + 2 * floor)
    s3d.cut(ob, tail)
    ob = add_rim(ob, w, d, wall, rim)
    return add_flutes(ob, w, d, wall, groove, low, rim)


def add_rim(ob, w, d, t, z):
    rail = s3d.at(s3d.extrude("side rim", s3d.rect(w, 2 * t), t), y=d / 2 - t, z=z)
    s3d.fillet(rail, t / 2, edges="all")
    twin = s3d.transform(s3d.copy(rail), mirror="y")
    end = s3d.at(s3d.extrude("end rim", s3d.rect(2 * t, d), t), x=w / 2 - t, z=z)
    s3d.fillet(end, t / 2, edges="all")
    return s3d.join(ob, rail, twin, end)


def add_flutes(ob, w, d, t, g, low, top):
    cutter = s3d.extrude("side grooves", s3d.rect(2 * t, 2 * g), top - low)
    copies = s3d.at(cutter, on=s3d.grid(4, 2, (w - 5 * t) / 4, d - 2 * t), z=low)
    s3d.cut(ob, copies)
    cutter = s3d.extrude("end grooves", s3d.rect(2 * g, 2 * t), top - low)
    copies = s3d.at(cutter, on=s3d.grid(1, 3, 0, (w - 5 * t) / 4), x=w / 2 - t, z=low)
    return s3d.cut(ob, copies)


def part_b(name, length=120.02, width=60, thickness=10, tab_length=20, pin_d=5, bore_d=4.9):
    spine_length = length - thickness
    plate = s3d.at(s3d.extrude(name, s3d.rect(spine_length, width / 2), thickness, both=True), x=-thickness / 2)
    left_x = -length / 2 + tab_length + tab_length / 2
    right_x = length / 2 - thickness - tab_length / 2
    left = s3d.at(s3d.extrude("left_tab", s3d.rect(tab_length, width), thickness, both=True), x=left_x)
    right = s3d.at(s3d.extrude("right_tab", s3d.rect(tab_length, width), thickness, both=True), x=right_x)
    plate = s3d.join(plate, left, right)
    return add_sleeve(plate, length / 2, width / 2 - thickness, thickness, pin_d, bore_d)


def add_sleeve(plate, tip_x, y, length, diameter, bore):
    sleeve = s3d.extrude("sleeve", s3d.circle(diameter), length, both=True)
    sleeve = s3d.at(sleeve, x=tip_x - length / 2, y=y, ry=90)
    plate = s3d.join(plate, sleeve)
    return s3d.hole(plate, bore, depth=length, on=s3d.Frame((tip_x, y, 0), normal=(1, 0, 0)))


def truck_wheel(name, width=10, diameter=40, bore_d=17.68, bore_depth=3, pin_d=4.63, pin_length=1.4):
    wheel = s3d.at(s3d.extrude(name, s3d.circle(diameter), width, both=True), ry=90)
    s3d.fillet(wheel, 2.5, edges="all")
    s3d.hole(wheel, bore_d, depth=bore_depth, on=s3d.Frame((width / 2, 0, 0), normal=(1, 0, 0)))
    pin = s3d.at(s3d.extrude("pin", s3d.circle(pin_d), pin_length, both=True), x=2.7, ry=90)
    s3d.join(wheel, pin)
    return wheel


def truck_cab(
    name,
    w=65,
    d=63,
    h=63.94,
    roof=8.03,
    radius=5,
    step_z=-11.69,
    post_d=7.5,
    post_h=15,
    cap_d=9.5,
    cap_h=8.91,
    inset=2.5,
):
    low = -h / 2
    left = -w / 2
    shoulder = left + radius
    neck = left + 17.5
    outline = s3d.poly(
        [
            (left, low + radius),
            s3d.arc(center=(shoulder, low + radius), r=radius, start=180, end=270),
            (w / 2, low),
            (w / 2, roof),
            (neck + radius, roof),
            s3d.arc(center=(neck + radius, roof - radius), r=radius, start=90, end=180),
            (neck, step_z + radius),
            s3d.arc(center=(neck - radius, step_z + radius), r=radius, start=0, end=-90),
            (shoulder, step_z),
            s3d.arc(center=(shoulder, step_z - radius), r=radius, start=90, end=180),
        ]
    )
    cab = s3d.at(s3d.extrude(name, outline, d - 3, both=True), rx=90)
    cab = roof_mount(cab, w / 2 - 2 * radius, 4 * radius, roof, post_d, post_h, cap_d, cap_h, h)
    return glazing(cab, neck, d - 3, roof, radius, inset)


def roof_mount(cab, x, y, z, diameter, length, cap_d, cap_h, h):
    stem = s3d.at(s3d.cylinder("stem", diameter, length), x=x, y=y, z=z)
    cap = s3d.at(s3d.cylinder("cap", cap_d, cap_h), x=x, y=y, z=z + length)
    slope = 0.46 / 0.89
    top = h / 2 - cap_d / 2 * slope
    cutter = s3d.at(
        s3d.extrude(
            "slope",
            s3d.poly(
                [(x - cap_d, top - cap_d * slope), (x + cap_d, top + cap_d * slope), (x + cap_d, h), (x - cap_d, h)]
            ),
            cap_d * 2,
            both=True,
        ),
        rx=90,
        y=y,
    )
    s3d.cut(cap, cutter)
    s3d.join(cab, stem, cap)
    s3d.hole(cab, 5, on=s3d.Frame((x, y, h / 2)), depth=22.74)
    return cab


def glazing(cab, neck, depth, roof, r, inset):
    s3d.pocket(cab, s3d.rect(4 * r, 2 * r), depth=inset, on=s3d.Frame((neck, 0, roof - 2 * r), normal=(-1, 0, 0)))
    s3d.pocket(cab, s3d.rect(4 * r, 3 * r), depth=inset, on=s3d.Frame((0, depth / 2, roof - 2 * r), normal=(0, 1, 0)))
    s3d.pocket(cab, s3d.rect(4 * r, 3 * r), depth=inset, on=s3d.Frame((0, -depth / 2, roof - 2 * r), normal=(0, -1, 0)))
    handle = s3d.at(s3d.box("handle", inset / 2, 3, r), x=2 * r, y=depth / 2, z=roof - 6 * r)
    twin = s3d.transform(s3d.copy(handle), mirror="y")
    return s3d.join(cab, handle, twin)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def slotted_grille(name, length=30, width=3, height=10.28, radius=2.5, slot_width=3, inner_pitch=6, outer_pitch=19):
    shoulder = height / 2 - radius
    web = s3d.at(s3d.extrude(name, s3d.rect(width, 2 * shoulder), length, both=True), rx=90)
    rail = s3d.at(
        s3d.extrude("rail", s3d.circle(2 * radius), length, both=True), x=radius - width / 2, z=shoulder, rx=90
    )
    twin = s3d.transform(s3d.copy(rail), mirror="z")
    web = s3d.join(web, rail, twin)
    clip = s3d.extrude("envelope", s3d.rect(width, length), height, both=True)
    web = s3d.intersect(web, clip)
    cut_slots(web, width, slot_width, 2 * shoulder, inner_pitch)
    cut_slots(web, width, slot_width, 2 * shoulder, outer_pitch)
    return web


def cut_slots(ob, thickness, slot_width, slot_height, pitch):
    face = s3d.Frame((thickness / 2, 0, 0), normal=(1, 0, 0))
    s3d.pocket(ob, s3d.rect(slot_width, slot_height), depth=thickness, on=s3d.grid(2, px=pitch, on=face))
