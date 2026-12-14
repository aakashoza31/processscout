import sand3d as s3d


def rotary_switch():
    rotor = rotor_body()
    housing = switch_case(rotor, "housing", x=-0.03, y=9.52, z=9.97)
    return s3d.assembly("rotary_switch", rotor, housing)


def switch_case(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    housing = s3d.at(housing_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", housing, frame, kind="continuous")
    return housing


def rotor_body():
    rotor_shaft_piece = rotor_shaft("rotor_shaft", diameter=5, length=10, flat_z=1, flat_y=1.5)
    rotor_shaft_piece = s3d.transform(rotor_shaft_piece, x=-0.03, y=9.52, z=4.97, rx=0, ry=0, rz=0)
    return s3d.group("rotor", rotor_shaft_piece)


def housing_body(name):
    housing_piece = switch_housing(
        f"{name}_piece",
        width=42,
        depth=31,
        height=20.5,
        body_d=28,
        rear_width=15,
        base_t=1.5,
        ear_d=7,
        ear_t=0.8,
        screw_d=4.2,
        boss_d=9,
        boss_bore=5,
        boss_y=9.5,
    )
    housing_piece = s3d.transform(housing_piece, x=0, y=-9.5, z=10.25, rx=0, ry=0, rz=0)
    return s3d.group(name, housing_piece)


def rotor_shaft(name, diameter=5, length=10, flat_z=1, flat_y=1.5):
    shaft = s3d.at(s3d.cylinder(name, diameter, length), z=-length / 2)
    lower_length = length / 2 + flat_z
    tool = s3d.extrude("flat_tool", s3d.rect(diameter * 2, diameter), lower_length, both=True)
    tool = s3d.at(tool, y=flat_y + diameter / 2, z=(flat_z - length / 2) / 2)
    other = s3d.transform(s3d.copy(tool), mirror="y")
    s3d.cut(shaft, tool, other)
    return shaft


def switch_housing(
    name,
    width=42,
    depth=31,
    height=20.5,
    body_d=28,
    rear_width=15,
    base_t=1.5,
    ear_d=7,
    ear_t=0.8,
    screw_d=4.2,
    boss_d=9,
    boss_bore=5,
    boss_y=9.5,
):
    axis_y = depth / 2 - body_d / 2
    bottom = -height / 2 + base_t
    body_h = height - base_t
    body = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h), y=axis_y, z=bottom)
    rear_depth = depth / 2 + axis_y
    rear = s3d.at(
        s3d.extrude("rear", s3d.rect(rear_width, rear_depth), body_h),
        y=axis_y - rear_depth / 2,
        z=bottom,
    )
    flange = s3d.at(s3d.extrude("mounting_flange", s3d.slot(width, ear_d), ear_t), y=axis_y, z=bottom)
    boss = s3d.at(s3d.cylinder("bottom_boss", boss_d, base_t), y=boss_y, z=-height / 2)
    body = s3d.join(body, rear, flange, boss)
    mounting_bores(body, screw_d, width - ear_d, axis_y, bottom + ear_t, ear_t)
    underside_bore(body, boss_bore, boss_y, -height / 2, base_t)
    return body


def mounting_bores(ob, diameter, pitch, y, z, depth):
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch).move(y=y, z=z), depth=depth)


def underside_bore(ob, diameter, y, z, depth):
    return s3d.hole(ob, diameter, on=s3d.Frame((0, y, z), normal=(0, 0, -1)), depth=depth)
