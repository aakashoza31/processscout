import sand3d as s3d


def stereo_cabinet():
    amplifier = amplifier_body()
    sliding_chassis = chassis(amplifier, "sliding_chassis", x=-0.03, y=153.37, z=41.02, rx=-90)
    return s3d.assembly("stereo_cabinet", amplifier, sliding_chassis, sliding_chassis=sliding_chassis)


def chassis(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_chassis = s3d.at(sliding_chassis_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_chassis, frame, kind="prismatic", range=(0, 179.3))
    return sliding_chassis


def amplifier_body():
    left_side_piece = s3d.transform(left_side("amplifier_body_left_side"), x=-257.03, y=57.64, z=536.02, rz=90)
    shelves_1 = s3d.transform(shelves("amplifier_body_shelves_1"), x=-0.03, y=23.64, z=936.02, rx=90)
    amplifier_piece = s3d.transform(
        block("amplifier_body_amplifier", sx=440, sy=350, sz=130), x=-0.03, y=-46.36, z=810.02
    )
    cd_player_piece = s3d.transform(
        block("amplifier_body_cd_player", sx=350, sy=350, sz=40), x=-0.03, y=-46.36, z=965.02
    )
    shelves_2 = s3d.transform(shelves("amplifier_body_shelves_2"), x=-0.03, y=23.64, z=386.02, rx=90)
    cabinet_panels_1 = s3d.transform(
        cabinet_panels("amplifier_body_cabinet_panels_1"), x=-0.03, y=57.64, z=18.02, rx=-90
    )
    inner_panel_piece = s3d.transform(
        block("amplifier_body_inner_panel", sx=478, sy=2, sz=710), x=-0.03, y=280.64, z=386.02
    )
    cabinet_door_piece = s3d.transform(cabinet_door("amplifier_body_cabinet_door"), x=-0.03, y=320.64, z=536.02)
    cabinet_panels_2 = s3d.transform(
        cabinet_panels("amplifier_body_cabinet_panels_2"), x=-0.03, y=57.64, z=1054.02, rx=90, rz=180
    )
    right_side_piece = s3d.transform(right_side("amplifier_body_right_side"), x=256.97, y=57.64, z=536.02, rz=-90)
    shelves_3 = s3d.transform(shelves("amplifier_body_shelves_3"), x=-0.03, y=23.64, z=561.02, rx=90)
    turntable_piece = s3d.transform(
        block("amplifier_body_turntable", sx=440, sy=350, sz=80), x=-0.03, y=57.64, z=1112.02
    )
    shelves_4 = s3d.transform(shelves("amplifier_body_shelves_4"), x=-0.03, y=23.64, z=736.02, rx=90)
    return s3d.group(
        "amplifier_body",
        left_side_piece,
        shelves_1,
        amplifier_piece,
        cd_player_piece,
        shelves_2,
        cabinet_panels_1,
        inner_panel_piece,
        cabinet_door_piece,
        cabinet_panels_2,
        right_side_piece,
        shelves_3,
        turntable_piece,
        shelves_4,
    )


def sliding_chassis_body(name):
    support_rails_1 = s3d.transform(
        block(f"{name}_support_rails_1", sx=100, sy=18, sz=450), x=-216, y=-50, z=-243, rz=90
    )
    back_piece = s3d.transform(block(f"{name}_back", sx=450, sy=18, sz=300), x=0, y=-150, z=-9, rx=90)
    front_piece = s3d.transform(block(f"{name}_front", sx=470, sy=18, sz=120), x=0, y=-58, z=-477, rx=90)
    support_rails_2 = s3d.transform(
        block(f"{name}_support_rails_2", sx=100, sy=18, sz=450), x=216, y=-50, z=-243, rz=90
    )
    bottom_piece = s3d.transform(block(f"{name}_bottom", sx=468, sy=2, sz=450), x=0, y=1, z=-234, ry=90)
    return s3d.group(name, support_rails_1, back_piece, front_piece, support_rails_2, bottom_piece)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def left_side(name, width=550, depth=36, height=1000):
    panel = s3d.extrude(name, s3d.rect(width, depth), height)
    return s3d.at(panel, z=-height / 2)


def shelves(name, width=478, thickness=18, height=490, bore_d=8, bore_z=205):
    panel = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    return shelf_bore(panel, bore_d, bore_z)


def shelf_bore(panel, d, z):
    return s3d.hole(panel, d, on=s3d.local(panel, z=z, ry=90))


def cabinet_panels(name, width=550, thickness=36, height=550):
    panel = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    groove_depth = thickness / 7.2
    groove_height = height / 137.5
    lower_groove = s3d.at(
        s3d.extrude("lower_groove", s3d.rect(width, groove_depth), groove_height, both=True),
        y=-thickness / 2 + groove_depth / 2,
        z=height / 2 - 52,
    )
    upper_groove = s3d.at(
        s3d.extrude("upper_groove", s3d.rect(width, groove_depth), groove_height, both=True),
        y=-thickness / 2 + groove_depth / 2,
        z=height / 2 - 12,
    )
    s3d.cut(panel, lower_groove, upper_groove)
    return panel


def cabinet_door(name, width=485, thickness=2, height=1010):
    door = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    notch_width = width / 8
    notch_height = height / 18
    notch = s3d.at(s3d.extrude("notch", s3d.rect(notch_width, thickness * 2), notch_height), z=-height / 2)
    return s3d.cut(door, notch)


def right_side(name, width=550, thickness=36, height=1000, hole_d=4):
    plate = s3d.extrude(name, s3d.rect(width, thickness), height, both=True)
    face_grid = s3d.grid(2, 4, width - 65, (height - 200) / 3, on=s3d.Frame(normal=(0, 1, 0), up=(0, 0, 1)))
    s3d.hole(plate, hole_d, on=face_grid)
    return plate
