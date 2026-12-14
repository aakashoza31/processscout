import sand3d as s3d
import math


def bench_top_spindle():
    spindle_support = spindle_support_body()
    spacer_carrier = spacer(spindle_support, "spacer_carrier", x=66.36, y=0.02, z=200, ry=-90)
    spindle_rotor = spindle_chuck(spacer_carrier, "spindle_rotor", z=-15, rz=90)
    return s3d.assembly("bench_top_spindle", spindle_support, spacer_carrier, spindle_rotor)


def spacer(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spacer_carrier = s3d.at(spacer_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spacer_carrier, frame, kind="continuous")
    return spacer_carrier


def spindle_chuck(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle_rotor = s3d.at(spindle_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle_rotor, frame, kind="continuous")
    return spindle_rotor


def spindle_support_body():
    pillow_block_1 = s3d.transform(pillow_block("pillow_block_1"), x=48.86, y=0.02, z=191.25, rx=0, ry=0, rz=0)
    lower_mount_rail_piece = s3d.transform(
        lower_mount_rail("lower_mount_rail_piece"), x=-46.64, y=-74.98, z=5, rx=0, ry=0, rz=0
    )
    pillow_block_2 = s3d.transform(pillow_block("pillow_block_2"), x=-29.14, y=0.02, z=191.25, rx=0, ry=0, rz=0)
    back_panel_piece = s3d.transform(block("back_panel_piece", 5, 150, 150), x=75.86, y=0.02, z=75, rx=0, ry=0, rz=0)
    upper_mount_rail_piece = s3d.transform(
        upper_mount_rail("upper_mount_rail_piece"), x=-46.64, y=75.02, z=5, rx=0, ry=0, rz=0
    )
    side_panel_1 = s3d.transform(block("side_panel_1", 150, 10, 130), x=-1.64, y=-69.98, z=75, rx=0, ry=0, rz=0)
    rear_brace_piece = s3d.transform(block("rear_brace_piece", 5, 210, 60), x=-164.14, y=0.02, z=40, rx=0, ry=0, rz=0)
    base_plate_piece = s3d.transform(base_plate("base_plate_piece"), x=-1.64, y=0.02, z=145, rx=0, ry=0, rz=0)
    side_panel_2 = s3d.transform(block("side_panel_2", 150, 10, 130), x=-1.64, y=70.02, z=75, rx=0, ry=0, rz=0)
    return s3d.group(
        "spindle_support",
        pillow_block_1,
        lower_mount_rail_piece,
        pillow_block_2,
        back_panel_piece,
        upper_mount_rail_piece,
        side_panel_1,
        rear_brace_piece,
        base_plate_piece,
        side_panel_2,
    )


def spacer_carrier_body(name):
    piece = s3d.transform(spacer_ring(f"{name}_piece"), x=0, y=0, z=-7.5, rx=0, ry=90, rz=0)
    return s3d.group(name, piece)


def spindle_rotor_body(name):
    flanged_spindle_piece = s3d.transform(
        flanged_spindle(f"{name}_flanged_spindle"), x=0, y=0, z=124, rx=0, ry=90, rz=0
    )
    jaw_chuck_piece = s3d.transform(jaw_chuck(f"{name}_jaw_chuck"), x=0.09, y=0.09, z=-59.1, rx=0, ry=90, rz=-90)
    return s3d.group(name, flanged_spindle_piece, jaw_chuck_piece)


def pillow_block(
    name,
    width=35,
    length=140,
    height=82.5,
    base_h=30,
    outer_d=65,
    bore_d=35,
    relief_d=20,
    mounting_d=12,
    mounting_pitch=112,
):
    bottom = -height / 2
    deck = bottom + base_h
    center = height / 2 - outer_d / 2
    relief_z = deck + relief_d / 2
    spacing = math.sqrt(((outer_d + relief_d) / 2) ** 2 - (center - relief_z) ** 2)
    angle = math.degrees(math.atan2(center - relief_z, spacing))
    profile = s3d.poly(
        [
            (-length / 2, bottom),
            (length / 2, bottom),
            (length / 2, deck),
            (spacing, deck),
            s3d.arc(center=(spacing, relief_z), r=relief_d / 2, start=270, end=180 - angle),
            s3d.arc(center=(0, center), r=outer_d / 2, start=-angle, end=180 + angle),
            s3d.arc(center=(-spacing, relief_z), r=relief_d / 2, start=angle, end=-90),
            (-length / 2, deck),
        ]
    )
    block = s3d.transform(s3d.extrude(name, profile, width, both=True), rx=90, rz=90)
    bearing_bore(block, bore_d, width, center)
    mounting_bores(block, mounting_d, mounting_pitch, height)
    return block


def bearing_bore(block, diameter, width, center):
    return s3d.hole(block, diameter, on=s3d.Frame(origin=(width / 2, 0, center), normal=(1, 0, 0)))


def mounting_bores(block, diameter, pitch, height):
    return s3d.hole(block, diameter, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame(origin=(0, 0, height / 2))))


def lower_mount_rail(name, w=240, d=60, t=10, hole_d=12):
    rail = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    s3d.hole(rail, hole_d, on=[(-80, -15), (0, -15), (90, -15)])
    return rail


def flanged_spindle(
    name,
    *,
    length=286,
    shaft_d=35,
    shaft_l=267,
    collar_d=37,
    collar_l=3,
    flange_d=120,
    flange_l=16,
    bore_d=20,
    recess_d=107,
    recess_depth=5,
    bolt_d=10.2,
    bolt_offset=33.94,
):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(shaft_d), shaft_l, both=True), z=(shaft_l - length) / 2)
    collar = s3d.at(
        s3d.extrude("collar", s3d.circle(collar_d), collar_l, both=True),
        z=length / 2 - flange_l - collar_l / 2,
    )
    flange = s3d.at(s3d.extrude("flange", s3d.circle(flange_d), flange_l, both=True), z=(length - flange_l) / 2)
    spindle = s3d.join(shaft, collar, flange)
    axial_bores(spindle, bore_d, recess_d, recess_depth)
    mounting_holes(spindle, bolt_d, bolt_offset, flange_l, recess_depth)
    return s3d.transform(spindle, ry=90)


def axial_bores(ob, bore_d, recess_d, recess_depth):
    top = s3d.bbox(ob, "+Z")
    s3d.hole(ob, bore_d, on=top)
    s3d.hole(ob, recess_d, depth=recess_depth, on=top)


def mounting_holes(ob, diameter, offset, flange_l, recess_depth):
    floor = s3d.bbox(ob, "+Z").offset(-recess_depth)
    s3d.hole(
        ob,
        diameter,
        depth=flange_l - recess_depth,
        on=s3d.grid(2, 2, offset * 2, offset * 2, on=floor),
    )


def block(name, sx=5, sy=150, sz=150):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def spacer_ring(name):
    ob = s3d.extrude(name, s3d.circle(45.0), 15.0, both=True)
    s3d.hole(ob, 35.0)
    return s3d.at(ob, ry=90)


def upper_mount_rail(name, length=240, width=60, thickness=10, hole_d=12):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    s3d.hole(rail, hole_d, on=[(-80, 15), (90, 15), (0, 12.16)])
    return rail


def jaw_chuck(
    name,
    diameter=120,
    rear_d=107,
    rear_x=-45.1,
    front_x=14.9,
    jaw_width=20,
    jaw_height=59,
    step=10,
    rise=17,
    bore_d=10,
    bore_pitch=48,
    bore_depth=25,
):
    radius = diameter / 2
    body = s3d.revolve(
        name,
        s3d.poly(
            [
                (0, rear_x),
                (rear_d / 2 - 2, rear_x),
                (rear_d / 2, rear_x + 2),
                (rear_d / 2, rear_x + 5),
                (radius - 2, rear_x + 5),
                (radius, rear_x + 7),
                (radius, front_x - 5),
                (radius - 5, front_x),
                (0, front_x),
            ]
        ),
    )
    jaws = stepped_jaws(name + "_jaws", front_x, jaw_width, jaw_height, step, rise)
    s3d.join(body, jaws)
    rear_holes(body, bore_d, bore_pitch, bore_depth, rear_x)
    return s3d.transform(body, ry=90)


def stepped_jaws(name, front, width, height, step, rise):
    profile = s3d.poly(
        [
            (0, front),
            (0, front + 3 * step),
            (-(height - 2 * rise), front + 3 * step),
            (-(height - 2 * rise), front + 2 * step),
            (-(height - rise), front + 2 * step),
            (-(height - rise), front + step),
            (-height, front + step),
            (-height, front),
        ]
    )
    jaw = s3d.extrude(name, profile, width, both=True)
    return s3d.at(jaw, on=s3d.ring(3, 0).turn(rx=90))


def rear_holes(body, d, pitch, depth, x):
    return s3d.hole(
        body,
        d,
        depth=depth,
        on=s3d.ring(4, pitch, start=45, on=s3d.Frame(origin=(0, 0, x), normal=(0, 0, -1))),
    )


def base_plate(name, width=150, depth=150, thickness=10, bore_d=12):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(2, 2, 78, 112).move(x=11.5))
    return plate
