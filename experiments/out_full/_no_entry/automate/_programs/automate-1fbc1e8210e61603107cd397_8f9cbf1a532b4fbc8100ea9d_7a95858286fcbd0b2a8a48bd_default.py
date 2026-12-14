import math
import sand3d as s3d


def rocket():
    part_a = part_a_body()
    fin_can_carriage = carriage(part_a, "fin_can_carriage", x=-0.01, y=0.04, z=0.03)
    nose_cone_carriage = sliding_spinning_carriage(part_a, "nose_cone_carriage", x=-0.01, y=0.04, z=166.25)
    return s3d.assembly("rocket", part_a, fin_can_carriage, nose_cone_carriage)


def part_a_body():
    rocket_tube_piece = s3d.transform(rocket_tube("rocket_tube_piece"), x=-0.01, y=0.04, z=155.78, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", rocket_tube_piece)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(fin_can_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(0, 58.9))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def sliding_spinning_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(nose_cone_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-60.5, 0))
    s3d.joint(f"{name}_spin", carriage, frame, kind="continuous")
    return carriage


def fin_can_carriage_body(name):
    fin_can_piece = s3d.transform(fin_can(f"{name}_piece"), x=0, y=0, z=73.44, rx=0, ry=0, rz=0)
    return s3d.group(name, fin_can_piece)


def nose_cone_carriage_body(name):
    nose_cone_piece = s3d.transform(nose_cone(f"{name}_piece"), x=0, y=0, z=50, rx=0, ry=0, rz=0)
    return s3d.group(name, nose_cone_piece)


def rocket_tube(name):
    ob = s3d.extrude(name, s3d.circle(44.0), 100.0, both=True)
    s3d.hole(ob, 41.0)
    return s3d.at(ob)


def fin_can(
    name,
    body_d=44,
    bore_d=42,
    body_h=120,
    fin_r=61,
    fin_t=8,
    outer_d=163.95,
    inner_d=103.95,
    outer_z=-73.49,
    inner_z=-93.79,
    inner_x=13.18,
    body_z=13.44,
):
    tube = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h, both=True), z=body_z)
    fins = curved_fins(name, (body_d + bore_d) / 4, fin_r, fin_t, outer_d / 2, inner_d / 2, outer_z, inner_z, inner_x)
    tube = s3d.join(tube, fins)
    return axial_bore(tube, bore_d)


def axial_bore(ob, diameter):
    return s3d.hole(ob, diameter)


def curved_fins(name, root, tip, thickness, outer_r, inner_r, outer_z, inner_z, inner_x):
    outer_x = tip - outer_r
    outer_angle = math.degrees(math.acos((root - outer_x) / outer_r))
    inner_start = math.degrees(math.acos((root - inner_x) / inner_r))
    inner_end = math.degrees(math.acos((tip - inner_x) / inner_r))
    outline = s3d.poly(
        [
            s3d.arc(center=(outer_x, outer_z), r=outer_r, start=0, end=outer_angle),
            (root, inner_z + math.sqrt(inner_r**2 - (root - inner_x) ** 2)),
            s3d.arc(center=(inner_x, inner_z), r=inner_r, start=inner_start, end=inner_end),
        ]
    )
    fin = s3d.at(s3d.extrude(name + "_fin", outline, thickness, both=True), rx=90)
    return s3d.at(fin, on=s3d.ring(4, 0))


def nose_cone(name, d=41, shaft_d=39, shaft_h=30, lower_d=19, cone_h=10, tip_h=60, bore_d=5, bore_z=-25.55):
    height = cone_h + shaft_h + tip_h
    bottom = -height / 2
    shoulder = bottom + cone_h + shaft_h
    part = s3d.at(s3d.cylinder(name, shaft_d, shaft_h), z=bottom + cone_h)
    heel = s3d.at(s3d.cone("heel", lower_d, cone_h, d2=shaft_d), z=bottom)
    tip = s3d.at(s3d.cone("tip", d, tip_h), z=shoulder)
    part = s3d.join(part, heel, tip)
    return cross_bore(part, bore_d, bore_z)


def cross_bore(part, diameter, height):
    return s3d.hole(part, diameter, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
