import sand3d as s3d


def roller_tray():
    tray_base = tray_base_body()
    left_front_sleeve = roller(tray_base, "left_front_sleeve", x=217.47, y=-217.5, z=45.38, ry=90)
    side_rail_carrier = tray_side(tray_base, "side_rail_carrier", x=-222.27, y=217.48, z=45.38, ry=-90)
    left_rear_sleeve = roller(tray_base, "left_rear_sleeve", x=217.47, y=-133.39, z=10.46, ry=90)
    right_rear_sleeve = roller(tray_base, "right_rear_sleeve", x=217.47, y=217.48, z=45.38, ry=90)
    right_front_sleeve = roller(tray_base, "right_front_sleeve", x=217.47, y=133.37, z=10.46, ry=90)
    perforated_rail_carrier = pivoting_side(left_front_sleeve, "perforated_rail_carrier", z=-46.04, rx=180, rz=90)
    outer_left_sleeve = roller(side_rail_carrier, "outer_left_sleeve", y=-434.98, z=-4.76)
    inner_left_sleeve = roller(side_rail_carrier, "inner_left_sleeve", x=-34.92, y=-84.11, z=-4.76)
    inner_right_sleeve = roller(side_rail_carrier, "inner_right_sleeve", x=-34.92, y=-350.86, z=-4.76)
    outer_right_sleeve = roller(side_rail_carrier, "outer_right_sleeve", z=-4.76)
    left_crossbar = roller_support(perforated_rail_carrier, "left_crossbar", x=434.98, z=4.76, rx=180)
    right_crossbar = roller_support(perforated_rail_carrier, "right_crossbar", z=4.76, rx=-180)
    opposite_rail_carrier = far_side(outer_right_sleeve, "opposite_rail_carrier", z=-46.04, rz=90)
    inner_crossbar = roller_support(opposite_rail_carrier, "inner_crossbar", x=-84.11, y=34.93, z=-4.76)
    outer_crossbar = roller_support(opposite_rail_carrier, "outer_crossbar", x=-350.86, y=34.92, z=-4.76)
    return s3d.assembly(
        "roller_tray",
        tray_base,
        left_front_sleeve,
        side_rail_carrier,
        left_rear_sleeve,
        right_rear_sleeve,
        right_front_sleeve,
        perforated_rail_carrier,
        outer_left_sleeve,
        inner_left_sleeve,
        inner_right_sleeve,
        outer_right_sleeve,
        left_crossbar,
        right_crossbar,
        opposite_rail_carrier,
        inner_crossbar,
        outer_crossbar,
    )


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(sleeve_body(name), on=frame)
    return s3d.joint(f"{name}_spin", body, frame, kind="continuous")


def tray_side(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(side_rail_carrier_body(name), on=frame)
    return s3d.joint(f"{name}_spin", body, frame, kind="continuous")


def pivoting_side(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(perforated_rail_carrier_body(name), on=frame)
    return s3d.joint(f"{name}_spin", body, frame, kind="continuous")


def roller_support(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(crossbar_body(name), on=frame)
    return s3d.joint(f"{name}_spin", body, frame, kind="continuous")


def far_side(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(opposite_rail_carrier_body(name), on=frame)
    return s3d.joint(f"{name}_spin", body, frame, kind="continuous")


def tray_base_body():
    rail = s3d.transform(perforated_side_rail("perforated_side_rail_1"), x=219.85, y=-0.01, z=27.92)
    panel = s3d.transform(tray_panel("tray_panel"), x=-0.02, y=2.33, z=1.25)
    return s3d.group("tray_base", rail, panel)


def sleeve_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=15.88, length=46.04, bore=3.45), z=-23.02, ry=90)
    return s3d.group(name, piece)


def side_rail_carrier_body(name):
    piece = s3d.transform(side_rail(f"{name}_piece"), x=-17.46, y=-217.49, z=-2.38, ry=90)
    return s3d.group(name, piece)


def perforated_rail_carrier_body(name):
    piece = s3d.transform(perforated_side_rail(f"{name}_piece"), x=217.49, y=17.46, z=2.38, ry=90, rz=-90)
    return s3d.group(name, piece)


def crossbar_body(name):
    piece = s3d.transform(tube(f"{name}_piece", d=15.88, length=333.38, bore=4.57), z=-166.69, ry=90)
    return s3d.group(name, piece)


def opposite_rail_carrier_body(name):
    piece = s3d.transform(end_rail(f"{name}_piece"), x=-217.49, y=17.46, z=-2.38, ry=90, rz=-90)
    return s3d.group(name, piece)


def perforated_side_rail(name, thickness=4.76, length=450.85, height=50.8, bore=22.23):
    rail = s3d.extrude(name, s3d.rect(thickness, length), height, both=True)
    s3d.hole(rail, bore, on=[s3d.local(rail, y=-179.39, z=-9.52, ry=90), s3d.local(rail, y=179.39, z=-9.52, ry=90)])
    return rail


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob, ry=90)


def end_rail(name, width=4.76, length=450.85, height=50.8):
    large_d = 22.23
    small_d = 6.53
    large_y = 179.39
    small_y = 217.49
    large_z = -9.52
    small_z = 17.46
    rail = s3d.extrude(name, s3d.rect(width, length), height, both=True)
    large_tool = s3d.extrude("large_bore", s3d.circle(large_d), width, both=True)
    small_tool = s3d.extrude("small_bore", s3d.circle(small_d), width, both=True)
    large_a = s3d.at(s3d.copy(large_tool), y=-large_y, z=large_z, ry=90)
    large_b = s3d.at(large_tool, y=large_y, z=large_z, ry=90)
    small_a = s3d.at(s3d.copy(small_tool), y=-small_y, z=small_z, ry=90)
    small_b = s3d.at(small_tool, y=small_y, z=small_z, ry=90)
    s3d.cut(rail, large_a, large_b, small_a, small_b)
    return rail


def tray_panel(name, w=444.5, d=260.35, t=2.54):
    panel = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    panel = drill_row_pair(panel, w, d, t)
    return panel


def drill_row_pair(panel, w, d, t):
    hole_d = t * 1.25
    x0 = w / 2 - t * 1.25
    y_pitch = 25.4
    row = s3d.grid(2, 10, 50.8, y_pitch, on=panel.face("top")).move(x=x0 - 25.4)
    panel = s3d.hole(panel, hole_d, on=row)
    other = s3d.transform(s3d.copy(panel), mirror="x")
    return s3d.join(panel, other)


def side_rail(name, length=450.85, height=50.8, thick=4.76, bore_d=22.23):
    half = length / 2
    half_h = height / 2
    endcut = height * 0.45
    profile = s3d.poly(
        [
            (-half, -half_h + endcut),
            (-half, half_h),
            (half, half_h),
            (half, -half_h + endcut),
            (half - endcut, -half_h),
            (-half + endcut, -half_h),
        ]
    )
    rail = s3d.at(s3d.extrude(name, profile, thick, both=True), rx=90, rz=90)
    frames = [
        s3d.Frame(origin=(2.38, -179.39, -9.52), normal=(-1, 0, 0)),
        s3d.Frame(origin=(2.38, 179.39, -9.52), normal=(-1, 0, 0)),
    ]
    s3d.hole(rail, bore_d, on=frames)
    return rail
