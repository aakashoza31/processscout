import sand3d as s3d
import math


def hand_cranked_mechanism():
    part_e = part_e_body()
    crank_carriage = crank_linkage(part_e, "crank_carriage", x=49.34, y=-228.62, z=253.98, rx=-90)
    sliding_assembly = slider(crank_carriage, "sliding_assembly", x=-289.07, y=-292.84, z=101.6, rx=-90, rz=-44.63)
    return s3d.assembly("hand_cranked_mechanism", part_e, crank_carriage, sliding_assembly)


def crank_linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    crank_carriage = s3d.at(crank_carriage_body(name), on=frame)
    s3d.joint(f"{name}_spin", crank_carriage, frame, kind="continuous")
    return crank_carriage


def slider(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_assembly = s3d.at(sliding_assembly_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_assembly, frame, kind="prismatic", range=(0, 265.4))
    return sliding_assembly


def part_e_body():
    panel_1 = s3d.transform(block("panel_1", 508, 25.4, 508), x=49.34, y=-241.32, z=253.98)
    panel_2 = s3d.transform(block("panel_2", 508, 25.4, 508), x=49.34, y=266.68, z=279.38)
    panel_3 = s3d.transform(block("panel_3", 508, 25.4, 508), x=49.34, y=12.68, z=12.68, rx=90)
    return s3d.group("part_e_body", panel_1, panel_2, panel_3)


def crank_carriage_body(name):
    crossbar = s3d.transform(
        block(f"{name}_crossbar", 12.7, 101.6, 5.08), x=-37.47, y=-37.96, z=101.6, rx=90, rz=-44.63
    )
    spacer_block_1 = s3d.transform(
        block(f"{name}_spacer_block_1", 12.7, 12.7, 50.8), x=-17.84, y=-18.08, z=57.15, rx=90, rz=-44.63
    )
    crank_arm_piece = s3d.transform(crank_arm(f"{name}_crank_arm"), x=-297.99, y=-301.88, z=101.6, rx=90, rz=-44.63)
    pivot_pin_1 = s3d.transform(pivot_pin(f"{name}_pivot_pin_1"), x=0, y=0, z=0, rx=90)
    pivot_pin_2 = s3d.transform(pivot_pin(f"{name}_pivot_pin_2"), x=0, y=0, z=203.2, rx=90)
    spacer_block_2 = s3d.transform(
        block(f"{name}_spacer_block_2", 12.7, 12.7, 50.8), x=-17.84, y=-18.08, z=146.05, rx=90, rz=-44.63
    )
    connecting_rod_piece = s3d.transform(
        connecting_rod(f"{name}_connecting_rod"), x=-173.09, y=-175.34, z=101.6, rx=90, rz=-44.63
    )
    return s3d.group(
        name, crossbar, spacer_block_1, crank_arm_piece, pivot_pin_1, pivot_pin_2, spacer_block_2, connecting_rod_piece
    )


def sliding_assembly_body(name):
    shaft_collar = s3d.transform(tube(f"{name}_shaft_collar", 77.47, 25.4, 12.7), z=139.7)
    guide_sleeve = s3d.transform(tube(f"{name}_guide_sleeve", 77.47, 152.4, 76.45), z=50.8)
    mounting_hub_piece = s3d.transform(mounting_hub(f"{name}_mounting_hub"), z=-38.1, rx=180, rz=90)
    return s3d.group(name, shaft_collar, guide_sleeve, mounting_hub_piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def mounting_hub(name, d=78.74, h=25.4, bore_d=76.2, land=2.54, bolt_d=6.35, drill_angle=118):
    hub = s3d.extrude(name, s3d.circle(d), h, both=True)
    hub = recess(hub, bore_d, h, land, drill_angle)
    radial_bore(hub, bolt_d, d, -20.26, 9.83, 5.77)
    radial_bore(hub, bolt_d, d, 21.54, -7.38, 5.77)
    radial_bore(hub, bolt_d, d, -26.23, -12.72, -1.81)
    radial_bore(hub, bolt_d, d, 27.35, 9.33, -1.81)
    return hub


def recess(ob, diameter, height, land, angle):
    depth = diameter / 2 / math.tan(math.radians(angle / 2))
    tool = s3d.revolve(
        "drill recess",
        [
            (0, -height / 2),
            (diameter / 2, -height / 2),
            (diameter / 2, -height / 2 + land),
            (0, -height / 2 + land + depth),
        ],
    )
    return s3d.cut(ob, tool)


def radial_bore(ob, diameter, span, x, y, z):
    radius = math.hypot(x, y)
    frame = s3d.Frame((x / radius * span / 2, y / radius * span / 2, z), normal=(x / radius, y / radius, 0))
    return s3d.hole(ob, diameter, on=frame, depth=span / 2)


def crank_arm(name, diameter=76.2, thickness=25.4, chord_angle=20):
    radius = diameter / 2
    chord_distance = radius * math.cos(math.radians(45))
    blank = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    return clip_chords(blank, diameter, thickness, chord_distance, chord_angle)


def clip_chords(blank, diameter, thickness, distance, angle):
    cutter = s3d.extrude("clip", s3d.rect(diameter * 2, diameter), thickness * 2, both=True)
    cutter = s3d.at(cutter, y=distance + diameter / 2)
    cutter = s3d.transform(cutter, rz=angle)
    opposite = s3d.transform(s3d.copy(cutter), rz=180)
    return s3d.cut(blank, cutter, opposite)


def pivot_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 101.6, both=True), rx=90)


def connecting_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.45), 381.0, both=True))
