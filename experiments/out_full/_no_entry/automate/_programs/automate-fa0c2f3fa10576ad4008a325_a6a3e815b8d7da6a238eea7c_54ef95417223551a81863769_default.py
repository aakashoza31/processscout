import sand3d as s3d


def adjustable_support():
    fixed_bracket = fixed_bracket_body()
    rail_support = rail_mount(fixed_bracket, "rail_support", x=43.8, y=39.95, z=15.59, ry=90)
    moving_bracket = swing_bracket(rail_support, "moving_bracket", x=-138.06, rz=90)
    inner_body_obj = linear_slide(moving_bracket, "inner_body", x=-24.91, y=2.5, z=-75, ry=90, rz=180)
    bracket_bearing = bearing(moving_bracket, "bracket_bearing", x=-62.91, y=7.5, z=-45, rx=-90)
    carriage_bearing = bearing(inner_body_obj, "carriage_bearing", x=-30, y=-5, z=11.43, rx=90)
    return s3d.assembly(
        "adjustable_support",
        fixed_bracket,
        rail_support,
        moving_bracket,
        inner_body_obj,
        bracket_bearing,
        carriage_bearing,
    )


def rail_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rail = s3d.at(rail_support_body(name), on=frame)
    s3d.joint(f"{name}_spin", rail, frame, kind="continuous")
    return rail


def swing_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket = s3d.at(moving_bracket_body(name), on=frame)
    s3d.joint(f"{name}_spin", bracket, frame, kind="continuous")
    return bracket


def linear_slide(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(inner_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-19.4, 40.6))
    return carriage


def bearing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bushing = s3d.at(bearing_body(name), on=frame)
    s3d.joint(f"{name}_spin", bushing, frame, kind="continuous")
    return bushing


def fixed_bracket_body():
    piece = s3d.transform(support_bracket("support_bracket_1"), x=-1.2, y=0.04, z=15.59)
    return s3d.group("fixed_bracket", piece)


def rail_support_body(name):
    piece = s3d.transform(mounting_rail(f"{name}_piece"), x=-87.61, y=-17.41, z=1.25, ry=-90)
    return s3d.group(name, piece)


def moving_bracket_body(name):
    piece = s3d.transform(support_bracket(f"{name}_piece"), x=-39.91, z=-45, ry=-90, rz=-90)
    return s3d.group(name, piece)


def inner_body(name):
    piece = s3d.transform(sliding_carriage(f"{name}_piece"), x=-30, y=2.5, z=4.43, rx=-90)
    return s3d.group(name, piece)


def bearing_body(name):
    piece = s3d.transform(pivot_bushing(f"{name}_piece"), z=-7.5)
    return s3d.group(name, piece)


def support_bracket(
    name,
    w=90,
    d=90,
    t=15,
    opening_w=40,
    opening_l=60,
    tongue_w=10,
    tongue_t=5,
    bore_d=24,
    bore_y=-23,
    screw_d=5,
    screw_depth=7.5,
    screw_y=8.26,
    screw_pitch=31.65,
    screw_z=-0.11,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    mouth = s3d.at(s3d.extrude("opening", s3d.rect(opening_w, opening_l), t, both=True), y=(d - opening_l) / 2)
    s3d.cut(plate, mouth)
    s3d.hole(plate, bore_d, on=(0, bore_y))
    rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y, screw_z)
    side_bore(plate, screw_d, screw_depth, w / 2, screw_y + screw_pitch, 0)
    return plate


def mounting_rail(name, thickness=2.5, width=45, length=206.41, hole_d=4.5, hole_x=30, hole_z=140, row_offset=-17):
    plate = s3d.extrude(name, s3d.rect(thickness, width), length, both=True)
    frames = s3d.grid(2, 2, hole_z, hole_x).turn(ry=90).move(z=row_offset)
    s3d.hole(plate, hole_d, on=frames)
    return plate


def sliding_carriage(name, length=60, width=30, thickness=15, bore_d=24, bore_y=-7, end_land=20, groove_h=5):
    body = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    groove = s3d.extrude("end_groove", s3d.rect(length / 2 - end_land, width + 2), groove_h, both=True)
    left_groove = s3d.at(s3d.copy(groove), x=-(length / 2 + end_land) / 2)
    right_groove = s3d.at(s3d.copy(groove), x=(length / 2 + end_land) / 2)
    s3d.cut(body, left_groove, right_groove)
    s3d.hole(body, bore_d, on=(0, bore_y))
    return body


def pivot_bushing(name):
    ob = s3d.extrude(name, s3d.circle(24.0), 15.0, both=True)
    s3d.hole(ob, 18.0)
    return s3d.at(ob)


def rail_reliefs(plate, opening_w, opening_l, tongue_w, tongue_t, t, d):
    relief = s3d.extrude("rail relief", s3d.rect(tongue_w, opening_l), (t - tongue_t) / 2)
    relief = s3d.at(relief, x=(opening_w + tongue_w) / 2, y=(d - opening_l) / 2, z=tongue_t / 2)
    bottom = s3d.transform(s3d.copy(relief), mirror="z")
    opposite = s3d.transform(s3d.copy(relief), mirror="x")
    opposite_bottom = s3d.transform(s3d.copy(bottom), mirror="x")
    s3d.cut(plate, relief, bottom, opposite, opposite_bottom)


def side_bore(plate, diameter, depth, x, y, z):
    s3d.hole(plate, diameter, depth=depth, on=s3d.Frame((x, y, z), normal=(1, 0, 0)))
