import sand3d as s3d


def roller_conveyor():
    frame_and_panel = frame_and_panel_body()
    left_outer_roller = conveyor_roller(
        frame_and_panel, "left_outer_roller", x=-644.5, y=0.21, z=89.83, rx=89.65, ry=0.13, rz=-0.02
    )
    right_inner_roller = conveyor_roller(
        frame_and_panel, "right_inner_roller", x=460.39, y=-0.23, z=87.27, rx=-90.35, ry=0.13, rz=-0.02
    )
    right_middle_roller = conveyor_roller(
        frame_and_panel, "right_middle_roller", x=276.24, y=-0.16, z=87.7, rx=89.65, ry=0.13, rz=-0.02
    )
    right_inner_left_roller = conveyor_roller(
        frame_and_panel, "right_inner_left_roller", x=92.09, y=-0.08, z=88.13, rx=-90.35, ry=0.13, rz=-0.02
    )
    left_inner_roller = roller_with_bearing(
        frame_and_panel, "left_inner_roller", x=-460.35, y=0.14, z=89.41, rx=-90.35, ry=0.13, rz=-0.02
    )
    left_middle_roller = conveyor_roller(
        frame_and_panel, "left_middle_roller", x=-276.2, y=0.06, z=88.98, rx=-90.35, ry=0.13, rz=-0.02
    )
    right_outer_roller = conveyor_roller(
        frame_and_panel, "right_outer_roller", x=644.54, y=-0.3, z=86.85, rx=-90.35, ry=0.13, rz=-0.02
    )
    left_inner_right_roller = roller_with_bearing(
        frame_and_panel, "left_inner_right_roller", x=-92.06, y=-0.01, z=88.55, rx=-90.35, ry=0.13, rz=-0.02
    )
    return s3d.assembly(
        "roller_conveyor",
        frame_and_panel,
        left_outer_roller,
        right_inner_roller,
        right_middle_roller,
        right_inner_left_roller,
        left_inner_roller,
        left_middle_roller,
        right_outer_roller,
        left_inner_right_roller,
    )


def conveyor_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller = s3d.at(roller_body(name), on=frame)
    s3d.joint(f"{name}_spin", roller, frame, kind="continuous")
    return roller


def roller_with_bearing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller = s3d.at(roller_body_(name), on=frame)
    s3d.joint(f"{name}_spin", roller, frame, kind="continuous")
    return roller


def frame_and_panel_body():
    part = s3d.transform(part_a("frame_and_panel_piece"), x=0.02, y=12.65, z=88.26, rx=-0.35, ry=0.13, rz=-0.02)
    panel = s3d.transform(
        bottom_panel("frame_and_panel_bottom_panel"), x=-0.16, y=12.18, z=8.89, rx=-0.35, ry=0.13, rz=-0.02
    )
    bearing = s3d.transform(roller_bearing("frame_and_panel_roller_bearing_7"), x=455.3, y=311.4, z=425.35)
    return s3d.group("frame_and_panel", part, panel, bearing)


def roller_body(name):
    bearing = s3d.transform(roller_bearing(f"{name}_roller_bearing"), z=-565.15)
    shaft = s3d.transform(roller_shaft(f"{name}_roller_shaft"), rx=90)
    return s3d.group(name, bearing, shaft)


def roller_body_(name):
    shaft = s3d.transform(roller_shaft(f"{name}_roller_shaft"), rx=90)
    bearing = s3d.transform(roller_bearing(f"{name}_roller_bearing"), z=565.15, rx=180)
    return s3d.group(name, shaft, bearing)


def part_a(name, w=1473.2, d=787.4, h=168.28, bore_d=31.75):
    wall = 50.8
    frame = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    opening = s3d.extrude("opening", s3d.rect(w - 2 * wall, d - 2 * wall), h + 2, both=True)
    s3d.cut(frame, opening)
    row_x = [644.52, 460.38, 276.22, -92.08, -460.38, -644.52]
    holes = s3d.at(s3d.cylinder("bore_tool", bore_d, wall), rx=90)
    for y in (-d / 2 + wall / 2, d / 2 - wall / 2):
        for x in row_x:
            tool = s3d.at(s3d.copy(holes), x=x, y=y, z=0)
            s3d.cut(frame, tool)
    return frame


def roller_bearing(name, outer_d=50.8, bore_d=31.75, height=114.3, shaft_length=91.44, bore_depth=76.2):
    body = s3d.extrude(name, s3d.circle(outer_d), height, both=True)
    body = round_end(body, height - shaft_length)
    body = blind_bore(body, bore_d, bore_depth)
    return body


def round_end(body, radius):
    return s3d.fillet(body, radius, edges="bottom")


def blind_bore(body, diameter, depth):
    return s3d.hole(body, diameter, depth=depth, on=body.face("top"))


def roller_shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(31.75), 1168.4, both=True), rx=90)


def bottom_panel(name):
    return s3d.extrude(name, s3d.rect(1371.6, 685.8), 9.53, both=True)
