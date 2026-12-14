import math
import sand3d as s3d


def linear_actuator():
    housing = housing_body()
    end_plate_carriage = carriage(housing, "end_plate_carriage", x=-0.01, y=-0.03, z=314.18)
    drive_rotor = rotor(housing, "drive_rotor", x=-0.01, y=-0.03, z=180, rz=40)
    return s3d.assembly("linear_actuator", housing, end_plate_carriage, drive_rotor)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    end_plate_carriage = s3d.at(end_plate_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", end_plate_carriage, frame, kind="prismatic", range=(-314.2, 0))
    return end_plate_carriage


def rotor(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_rotor = s3d.at(drive_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", drive_rotor, frame, kind="continuous")
    return drive_rotor


def housing_body():
    cylinder_housing_piece = cylinder_housing("cylinder_housing")
    cylinder_housing_piece = s3d.transform(cylinder_housing_piece, x=-0.01, y=-0.03, z=50, rz=90)
    return s3d.group("housing", cylinder_housing_piece)


def end_plate_carriage_body(name):
    end_plate_carriage_end_plate = s3d.transform(end_plate(f"{name}_end_plate"), x=0, y=0, z=10, rz=90)
    end_plate_carriage_spacer_ring = s3d.transform(spacer_ring(f"{name}_spacer_ring"), x=0, y=0, z=5)
    return s3d.group(name, end_plate_carriage_end_plate, end_plate_carriage_spacer_ring)


def drive_rotor_body(name):
    drive_rotor_piece = s3d.transform(drive_shaft(f"{name}_piece"), x=0, y=0, z=-69.85)
    return s3d.group(name, drive_rotor_piece)


def end_plate(
    name,
    d=98,
    t=20,
    bore_d=36,
    recess_d=70,
    lip_d=94.8,
    lip_depth=1,
    hole_d=4,
    pitch=90,
    sink_d=8,
    skin=0.05,
):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    plate = stepped_bore(plate, bore_d, recess_d, lip_d, t, lip_depth)
    plate = mounting_holes(plate, hole_d, pitch, sink_d)
    return s3d.shell(plate, skin, open="top")


def stepped_bore(plate, bore_d, recess_d, lip_d, t, lip_depth):
    s3d.hole(plate, bore_d)
    bottom = s3d.bbox(plate, "-Z")
    s3d.hole(plate, recess_d, depth=t / 2, on=bottom)
    s3d.hole(plate, lip_d, depth=lip_depth, on=bottom)
    return plate


def mounting_holes(plate, hole_d, pitch, sink_d):
    frames = s3d.grid(1, 2, py=pitch, on=s3d.bbox(plate, "+Z"))
    return s3d.hole(plate, hole_d, csk=(sink_d, 90), on=frames)


def cylinder_housing(
    name,
    d=98,
    h=100,
    lip_d=94.8,
    lip_h=1,
    cavity_d=91.2,
    rib_d=39,
    bore_d=30,
    recess_h=30,
    screw_d=4,
    screw_pitch=90,
    screw_depth=10,
):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), h - lip_h), z=-h / 2)
    lip = s3d.at(s3d.cylinder("lip", lip_d, lip_h), z=h / 2 - lip_h)
    body = s3d.join(body, lip)
    body = upper_cavity(body, cavity_d, rib_d, recess_h, h / 2)
    body = s3d.hole(body, bore_d, depth=recess_h, on=s3d.Frame((0, 0, h / 2 - recess_h)))
    body = lower_socket(body, bore_d, recess_h, h / 2)
    body = screw_holes(body, screw_d, screw_pitch, screw_depth, h / 2)
    return body


def upper_cavity(ob, outer_d, inner_d, depth, top, outer_sweep=140, inner_sweep=60):
    outer_half = outer_sweep / 2
    inner_half = inner_sweep / 2
    outline = s3d.poly(
        [
            s3d.arc(r=outer_d / 2, start=-outer_half, end=outer_half),
            s3d.arc(r=inner_d / 2, start=90 - inner_half, end=90 + inner_half),
            s3d.arc(r=outer_d / 2, start=180 - outer_half, end=180 + outer_half),
            s3d.arc(r=inner_d / 2, start=270 - inner_half, end=270 + inner_half),
        ]
    )
    return s3d.pocket(ob, outline, depth=depth, on=s3d.Frame((0, 0, top)))


def lower_socket(ob, diameter, depth, bottom):
    return s3d.pocket(ob, s3d.polygon(6, diameter), depth=depth, on=s3d.Frame((0, 0, -bottom), normal=(0, 0, -1)))


def screw_holes(ob, diameter, pitch, depth, top):
    return s3d.hole(ob, diameter, depth=depth, on=s3d.grid(1, 2, 0, pitch, on=s3d.Frame((0, 0, top))))


def drive_shaft(
    name,
    width=50,
    depth=91,
    height=139.7,
    shaft_d=30,
    hub_d=36,
    lower_h=29.7,
    collar_h=10,
    flange_h=30,
    groove=1.8,
    groove_d=73,
    sector_angle=50,
    bore_d=10,
):
    bottom = -height / 2
    flange_bottom = bottom + lower_h
    flange_top = flange_bottom + flange_h
    collar_top = flange_top + collar_h
    neck_top = collar_top + collar_h
    part = s3d.at(s3d.cylinder(name, shaft_d, lower_h), z=bottom)
    hub = s3d.at(s3d.cylinder("hub", hub_d, flange_h), z=flange_bottom)
    collar = s3d.at(s3d.cylinder("collar", width, collar_h), z=flange_top)
    neck = s3d.at(s3d.cylinder("neck", hub_d, collar_h), z=collar_top)
    upper = s3d.at(s3d.extrude("hex", s3d.polygon(6, shaft_d), height / 2 - neck_top), z=neck_top)
    wings = flange_sectors(depth / 2, groove_d / 2, groove, flange_h, sector_angle)
    wings = s3d.at(wings, z=flange_bottom)
    s3d.join(part, hub, collar, neck, upper, wings)
    cross_bore(part, bore_d, (neck_top + height / 2) / 2, shaft_d)
    return part


def cross_bore(part, diameter, z, shaft_d):
    return s3d.hole(part, diameter, on=s3d.Frame((0, -shaft_d / 2, z), (0, -1, 0)))


def flange_sectors(radius, groove_radius, groove, length, angle):
    mid = length / 2
    outline = s3d.poly(
        [
            (0, 0),
            (groove_radius - groove, 0),
            (groove_radius, groove),
            (groove_radius + groove, 0),
            (radius, 0),
            (radius, mid - groove),
            (radius - groove, mid),
            (radius, mid + groove),
            (radius, length),
            (groove_radius + groove, length),
            (groove_radius, length - groove),
            (groove_radius - groove, length),
            (0, length),
        ]
    )
    disc = s3d.revolve("grooved_flange", outline)
    sector = s3d.extrude(
        "sector",
        s3d.poly([(0, 0), s3d.arc(r=radius, start=90 - angle / 2, end=90 + angle / 2), (0, 0)]),
        length,
    )
    half = s3d.intersect(sector, disc)
    return s3d.join(half, s3d.transform(s3d.copy(half), mirror="y"))


def spacer_ring(name):
    ob = s3d.extrude(name, s3d.circle(70.0), 10.0, both=True)
    s3d.hole(ob, 50.0)
    return s3d.at(ob)
