import sand3d as s3d


def cabinet():
    part_c = part_c_body()
    hinged_door = door_leaf(part_c, "hinged_door", x=-299.94, y=48.08, z=447.49)
    swinging_panel = roof_flap(part_c, "swinging_panel", x=17.06, y=-91.36, z=1060.85, rx=90, ry=45.36, rz=90)
    second_door = door_leaf(
        part_c, "second_door", x=336.06, y=48.08, z=412.49, rz=-126.19, piece_rz=0, piece_x=-159, piece_y=9, piece_z=0
    )
    return s3d.assembly("cabinet", part_c, hinged_door, swinging_panel, second_door)


def door_leaf(
    parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, piece_x=-119.21, piece_y=105.6, piece_z=-35, piece_rz=-44.78
):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(door_body(name, piece_x, piece_y, piece_z, piece_rz), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def roof_flap(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(swinging_panel_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def part_c_body():
    shelf_1 = s3d.transform(block("shelf_1_piece", sx=600, sy=282, sz=18), x=18.06, y=-92.92, z=283.99)
    back_panel = s3d.transform(block("back_panel_piece", sx=600, sy=18, sz=877), x=18.06, y=-242.92, z=438.49)
    shelf_2 = s3d.transform(block("shelf_2_piece", sx=600, sy=282, sz=18), x=18.06, y=-92.92, z=558.99)
    front_rail = s3d.transform(block("front_rail_piece", sx=632, sy=18, sz=52), x=18.06, y=57.08, z=850.99)
    gable_panel_1 = s3d.transform(
        gable_panel("gable_panel_1_piece"), x=17.06, y=-191.77, z=949.05, rx=-90, ry=45.36, rz=90
    )
    cabinet_side_1 = s3d.transform(cabinet_side("cabinet_side_1_piece"), x=-290.94, y=-101.92, z=517.49)
    cabinet_side_2 = s3d.transform(cabinet_side("cabinet_side_2_piece"), x=327.06, y=-101.92, z=517.49)
    shelf_3 = s3d.transform(block("shelf_3_piece", sx=600, sy=282, sz=18), x=18.06, y=-92.92, z=833.99)
    shelf_4 = s3d.transform(block("shelf_4_piece", sx=600, sy=282, sz=18), x=18.06, y=-92.92, z=8.99)
    return s3d.group(
        "part_c_body",
        shelf_1,
        back_panel,
        shelf_2,
        front_rail,
        gable_panel_1,
        cabinet_side_1,
        cabinet_side_2,
        shelf_3,
        shelf_4,
    )


def door_body(name, x=-119.21, y=105.6, z=-35, rz=-44.78):
    piece = s3d.transform(block(f"{name}_piece", sx=318, sy=18, sz=825), x=x, y=y, z=z, rz=rz)
    return s3d.group(name, piece)


def swinging_panel_body(name):
    piece = s3d.transform(gable_panel(f"{name}_piece"), x=150.1, y=7.07, z=0, rz=-83.87)
    return s3d.group(name, piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def gable_panel(name, thickness=18, width=300, height=700):
    profile = s3d.poly(
        [
            (-thickness / 2, -width / 2),
            (thickness / 2, -width / 2 + thickness),
            (thickness / 2, width / 2),
            (-thickness / 2, width / 2),
        ]
    )
    return s3d.extrude(name, profile, height, both=True)


def cabinet_side(name, thickness=18, width=300, height=1035):
    half_width = width / 2
    half_height = height / 2
    roof_rise = half_width
    shoulder = half_height - roof_rise
    profile = s3d.poly(
        [
            (-half_width, -half_height),
            (half_width, -half_height),
            (half_width, shoulder),
            (0, half_height),
            (-half_width, shoulder),
        ]
    )
    panel = s3d.extrude(name, profile, thickness, both=True)
    return s3d.at(panel, rx=90, rz=90)
