import math
import sand3d as s3d


def rotary_drive_unit():
    part_a = part_a_body()
    rotor = spinning_rotor(part_a, "rotor", x=0.02, y=16.67, z=37.97, rx=90)
    return s3d.assembly("rotary_drive_unit", part_a, rotor, rotor=rotor)


def spinning_rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotor = s3d.at(rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotor, frame, kind="continuous")
    return rotor


def part_a_body():
    part_a_piece = s3d.transform(part_a("part_a_piece"), x=0.02, y=-12.7, z=34.91, rx=180)
    end_cover_plate_1 = s3d.transform(end_cover_plate("end_cover_plate_1"), x=0.02, y=18.26, z=34.79, rx=180)
    bearing_plate_piece = s3d.transform(bearing_plate("bearing_plate_piece"), x=0.02, y=-54.77, z=34.91, rx=180, rz=180)
    thrust_washer_piece = s3d.transform(thrust_washer("thrust_washer"), x=0.02, y=19.92, z=37.97)
    end_cover_plate_2 = s3d.transform(end_cover_plate("end_cover_plate_2"), x=0.02, y=21.43, z=34.79, rx=180)
    shaft_cover_plate_piece = s3d.transform(
        shaft_cover_plate("shaft_cover_plate_piece"), x=0.02, y=24.61, z=34.63, rx=180
    )
    return s3d.group(
        "part_a_body",
        part_a_piece,
        end_cover_plate_1,
        bearing_plate_piece,
        thrust_washer_piece,
        end_cover_plate_2,
        shaft_cover_plate_piece,
    )


def rotor_body(name):
    retaining_ring_1 = s3d.transform(retaining_ring(f"{name}_retaining_ring_1"), x=0, y=0, z=-4.76, ry=90)
    retaining_ring_2 = s3d.transform(retaining_ring(f"{name}_retaining_ring_2"), x=0, y=0, z=-1.59, ry=90)
    splined_rotor_piece = s3d.transform(splined_rotor(f"{name}_splined_rotor"), x=0, y=0, z=32.54, rx=-90)
    drive_shaft_piece = s3d.transform(drive_shaft(f"{name}_drive_shaft"), x=0, y=0, z=-25.4, ry=-90)
    return s3d.group(name, retaining_ring_1, retaining_ring_2, splined_rotor_piece, drive_shaft_piece)


def part_a(
    name,
    w=44.45,
    d=58.74,
    h=44.45,
    bore_d=34.92,
    boss_d=19.05,
    hole_d=9.53,
    boss_l=12.7,
    bore_z=0.39,
    left_wall=1.78,
    left_floor=3.365,
    right_wall=1.59,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    cross_bore(body, bore_d, d, bore_z)
    upper = s3d.at(s3d.extrude("upper_boss", s3d.circle(boss_d), boss_l), z=h / 2)
    lower = s3d.at(s3d.extrude("lower_boss", s3d.circle(boss_d), boss_l), z=-h / 2 - boss_l)
    s3d.join(body, upper, lower)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, h / 2)), depth=boss_l)
    s3d.hole(body, hole_d, on=s3d.Frame((0, 0, -h / 2), normal=(0, 0, -1)), depth=boss_l)
    triangular_relief(body, d, -w / 2 + left_wall, -h / 2 + left_floor, -w / 10, boss_l)
    triangular_relief(body, d, w / 2 - right_wall, -h / 2 + right_wall, w / 10, boss_l)
    return body


def cross_bore(body, diameter, length, height):
    return s3d.hole(body, diameter, on=s3d.Frame((0, length / 2, height), normal=(0, -1, 0)), depth=length)


def triangular_relief(body, length, outer_x, floor_z, inner_x, height):
    profile = s3d.poly([(outer_x, floor_z), (inner_x, floor_z), (outer_x, floor_z + height)])
    tool = s3d.extrude("triangular_relief", profile, length, both=True)
    return s3d.cut(body, s3d.at(tool, rx=90))


def retaining_ring(name, width=3.175, diameter=7.935):
    ring = s3d.torus(name, diameter, width)
    return s3d.at(ring, x=-width / 2, ry=90)


def end_cover_plate(name, width=44.45, thickness=3.18, hole_d=14.29, bore_offset=3.18):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    s3d.hole(plate, hole_d, on=(0, -bore_offset))
    return s3d.at(plate, rx=90)


def bearing_plate(
    name,
    w=44.45,
    depth=25.4,
    h=44.45,
    plate_t=9.53,
    boss_d=10.79,
    bore_d=9.53,
    pitch=31.76,
    pilot_d=7.94,
    pilot_depth=6.35,
    pilot_z=-3.17,
):
    back = depth / 2 - plate_t
    plate = s3d.at(s3d.extrude(name, s3d.rect(w, h), plate_t, both=True), rx=90, y=(depth - plate_t) / 2)
    plate = rear_bosses(plate, boss_d, depth - plate_t, pitch, back)
    plate = s3d.hole(plate, bore_d, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, depth / 2, -pitch / 2), (0, 1, 0))))
    plate = pilot_drill(plate, pilot_d, pilot_depth, pilot_z, depth / 2)
    return plate


def rear_bosses(plate, d, length, pitch, back):
    boss = s3d.cylinder("boss", d, length)
    bosses = s3d.at(boss, on=s3d.grid(2, 1, pitch, on=s3d.Frame((0, back, -pitch / 2), (0, -1, 0))))
    return s3d.join(plate, bosses)


def pilot_drill(plate, d, depth, z, front):
    frame = s3d.Frame((0, front, z), (0, 1, 0))
    plate = s3d.hole(plate, d, depth=depth, on=frame)
    tip_h = d / 2 / math.tan(math.radians(118 / 2))
    tip = s3d.at(s3d.cone("drill_point", d, tip_h), on=s3d.Frame((0, front - depth, z), (0, -1, 0)))
    return s3d.cut(plate, tip)


def thrust_washer(name):
    ob = s3d.extrude(name, s3d.circle(19.05), 0.16, both=True)
    s3d.hole(ob, 6.35)
    return s3d.at(ob, rx=90)


def splined_rotor(name, diameter=28.57, length=58.74, shaft_d=7.94, shaft_length=6.35, slot=4.76):
    rotor = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, y=shaft_length / 2)
    rotor = s3d.cut(rotor, slot_tools(length, diameter, slot, shaft_length / 2))
    shaft = s3d.at(s3d.extrude("shaft", s3d.circle(shaft_d), shaft_length, both=True), rx=90, y=-length / 2)
    return s3d.join(rotor, shaft)


def slot_tools(length, diameter, slot, y):
    tool = s3d.at(
        s3d.extrude("spline_slot", s3d.rect(diameter, slot), length, both=True), rx=90, x=slot + diameter / 2, y=y
    )
    opposite = s3d.transform(s3d.copy(tool), mirror="x")
    vertical = s3d.transform(s3d.copy(tool), ry=90)
    lower = s3d.transform(s3d.copy(vertical), mirror="z")
    return [tool, opposite, vertical, lower]


def drive_shaft(name, length=50.8, diameter=7.94, shaft_length=44.45, shaft_x=-3.18):
    shaft = s3d.extrude(name, s3d.circle(diameter), shaft_length, both=True)
    shaft = s3d.at(shaft, ry=90, x=shaft_x)
    end_length = length - shaft_length
    end = s3d.cone("end", diameter, end_length, d2=diameter / 2)
    end = s3d.at(end, ry=90, x=shaft_x + shaft_length / 2)
    s3d.join(shaft, end)
    return shaft


def shaft_cover_plate(name, width=44.45, thickness=3.18, bore_d=9.53):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.local(plate, rx=90), depth=thickness)
    return plate
