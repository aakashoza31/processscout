import math
import sand3d as s3d


def cable_reel():
    part_d = part_d_body()
    drive_assembly = assembly(part_d, "drive_assembly", x=78.69, y=-86.39, z=79.13, rx=-90)
    spool_hub = hub(part_d, "spool_hub", x=-0.93, y=-8.92, z=116.42, rx=-90)
    housing_pin = cross_pins(part_d, "housing_pin", x=-78.67, y=-35.59, z=79.13, rx=-90)
    shaft_pin = cross_pins(drive_assembly, "shaft_pin", z=50.8, range=(-101.6, 0))
    sliding_ring = ring(spool_hub, "sliding_ring", z=12.7, rx=180)
    return s3d.assembly("cable_reel", part_d, drive_assembly, spool_hub, housing_pin, shaft_pin, sliding_ring)


def assembly(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_shaft = s3d.at(drive_assembly_body(f"{name}"), on=frame)
    s3d.joint("drive_assembly_spin", drive_shaft, frame, kind="continuous")
    return drive_shaft


def hub(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    flanged_hub = s3d.at(spool_hub_body(f"{name}"), on=frame)
    s3d.joint("spool_hub_spin", flanged_hub, frame, kind="continuous")
    return flanged_hub


def cross_pins(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-101.6, 121.9)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cross_pin = s3d.at(pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cross_pin, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", cross_pin, frame, kind="continuous")
    return cross_pin


def ring(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    retaining_ring = s3d.at(sliding_ring_body(f"{name}"), on=frame)
    s3d.joint("sliding_ring_slide", retaining_ring, frame, kind="prismatic", range=(-12.7, 12.7))
    s3d.joint("sliding_ring_spin", retaining_ring, frame, kind="continuous")
    return retaining_ring


def part_d_body():
    bushing = s3d.transform(slotted_bushing("part_d_body_slotted_bushing"), x=0.01, y=35.53, z=115.95, rx=180, rz=180)
    housing = s3d.transform(reel_housing("part_d_body_reel_housing"), x=0.01, y=48.23, z=99.95, rx=180, rz=180)
    spool = s3d.transform(twin_spool("part_d_body_twin_spool"), x=-0.93, y=19.02, z=116.42)
    shaft = s3d.transform(rod("part_d_body_drive_shaft_2", d=25.15, length=101.6), x=-78.67, y=-86.39, z=79.13)
    return s3d.group("part_d_body", bushing, housing, spool, shaft)


def drive_assembly_body(name):
    piece = s3d.transform(rod(f"{name}_piece", d=25.15, length=101.6), rx=90)
    return s3d.group(name, piece)


def spool_hub_body(name):
    piece = s3d.transform(flanged_hub(f"{name}_piece"), z=27.94, rx=90)
    return s3d.group(name, piece)


def pin_body(name):
    piece = s3d.transform(rod(f"{name}_piece", d=25.15, length=50.8), z=25.4, rx=90)
    return s3d.group(name, piece)


def sliding_ring_body(name):
    piece = s3d.transform(retaining_ring(f"{name}_piece"), z=-15.24, rx=90)
    return s3d.group(name, piece)


def slotted_bushing(name, outer_d=134.62, length=152.4, bore_d=114.3):
    sleeve = s3d.extrude(name, s3d.circle(outer_d), length, both=True)
    sleeve = s3d.at(sleeve, rx=90)
    core = s3d.extrude("core", s3d.circle(bore_d), length + 2, both=True)
    core = s3d.at(core, rx=90)
    s3d.cut(sleeve, core)
    holes = s3d.ring(4, 55.4, start=-95, angle=190, on=s3d.Frame((0.39, -15.3, 29.9), normal=(0, 1, 0)))
    s3d.hole(sleeve, 19.05, depth=14, on=holes)
    return sleeve


def rod(name, d, length):
    return s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)


def reel_housing(
    name,
    d=199.9,
    length=177.8,
    cavity_d=187.96,
    crown_d=149.86,
    back=25.4,
    bore_d=134.87,
    bore_z=-16,
    ledge_z=34.8,
    bolt_pitch=157.36,
    bolt_z=20.82,
):
    housing = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    shaped_cavity(housing, cavity_d, crown_d, bore_z, ledge_z, length - back)
    rear_bores(housing, bore_d, bore_z, back, bolt_pitch, bolt_z)
    return housing


def shaped_cavity(ob, diameter, crown_d, crown_z, ledge_z, depth):
    radius = diameter / 2
    crown_r = crown_d / 2
    outer_angle = math.degrees(math.asin(ledge_z / radius))
    inner_angle = math.degrees(math.asin((ledge_z - crown_z) / crown_r))
    outer_x = math.sqrt(radius**2 - ledge_z**2)
    inner_x = math.sqrt(crown_r**2 - (ledge_z - crown_z) ** 2)
    profile = s3d.poly(
        [
            (-outer_x, ledge_z),
            s3d.arc(center=(0, 0), r=radius, start=180 - outer_angle, end=360 + outer_angle),
            (inner_x, ledge_z),
            s3d.arc(center=(0, crown_z), r=crown_r, start=inner_angle, end=180 - inner_angle),
            (-outer_x, ledge_z),
        ]
    )
    return s3d.pocket(ob, profile, depth=depth, on=s3d.bbox(ob, "+Y"))


def rear_bores(ob, diameter, z, thickness, pitch, bolt_z):
    rear = s3d.bbox(ob, "-Y")
    s3d.hole(ob, diameter, depth=thickness, on=rear.move(y=z))
    s3d.hole(ob, thickness, depth=thickness, on=s3d.grid(2, 1, pitch, on=rear.move(y=bolt_z)))
    return ob


def flanged_hub(name, flange_d=88.9, width=55.88, bore_d=38.1, neck_d=56.9, flange_t=12.7, pitch=43.18):
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_t, both=True), rx=90, y=-pitch / 2)
    other = s3d.transform(s3d.copy(flange), mirror="y")
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), width - 2 * flange_t, both=True), rx=90)
    part = s3d.join(flange, other, neck)
    s3d.hole(part, bore_d, on=s3d.Frame(normal=(0, 1, 0)))
    return part


def twin_spool(name, d=88.9, length=203.2, bore_d=31.75, pitch=129.54, neck_d=38.1, neck_length=55.88):
    flange_length = (length - neck_length) / 2
    flange_offset = pitch / 2
    flange = s3d.at(s3d.extrude(name + "_flange", s3d.circle(d), flange_length, both=True), z=flange_offset)
    opposite = s3d.transform(s3d.copy(flange), mirror="z")
    neck = s3d.extrude(name + "_neck", s3d.circle(neck_d), neck_length, both=True)
    body = s3d.join(flange, opposite, neck)
    s3d.hole(body, bore_d)
    body = s3d.at(body, rx=90)
    return s3d.transform(body, y=-flange_offset, z=-flange_offset)


def retaining_ring(name):
    ob = s3d.extrude(name, s3d.circle(88.9), 30.48, both=True)
    s3d.hole(ob, 56.9)
    return s3d.at(ob, rx=90)
