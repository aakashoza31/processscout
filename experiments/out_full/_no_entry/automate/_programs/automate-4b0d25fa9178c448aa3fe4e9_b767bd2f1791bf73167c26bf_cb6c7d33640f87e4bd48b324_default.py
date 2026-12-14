import sand3d as s3d


def gear_driven_clamp():
    clamp_housing = clamp_housing_body()
    drive_gear_rotor = drive_gear(clamp_housing, "drive_gear_rotor", x=50.77, y=7.92, z=0.04)
    top_carriage = moving_jaw(clamp_housing, "top_carriage", x=-0.03, y=-2.54, z=101.64, rx=-90)
    outer_roller = spinning_roller(clamp_housing, "outer_roller", x=50.77, y=58.72, z=50.84, rx=90)
    inner_roller = spinning_roller(clamp_housing, "inner_roller", x=50.77, y=7.92, z=0.04, rx=180)
    bracket_support = pivot_bracket(clamp_housing, "bracket_support", x=-0.03, y=-42.88, z=50.84)
    roller_link_bar = connecting_link(outer_roller, "roller_link_bar", z=-25.4)
    return s3d.assembly(
        "gear_driven_clamp",
        clamp_housing,
        drive_gear_rotor,
        top_carriage,
        outer_roller,
        inner_roller,
        bracket_support,
        roller_link_bar,
    )


def drive_gear(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    drive_gear_rotor = s3d.at(drive_gear_rotor_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", drive_gear_rotor, frame, kind="continuous")
    return drive_gear_rotor


def moving_jaw(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    top_carriage = s3d.at(sliding_bar_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", top_carriage, frame, kind="prismatic", range=(-40.3, 23.1))
    return top_carriage


def spinning_roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    outer_roller = s3d.at(roller_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", outer_roller, frame, kind="continuous")
    return outer_roller


def pivot_bracket(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bracket_support = s3d.at(bracket_support_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", bracket_support, frame, kind="continuous")
    return bracket_support


def connecting_link(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    roller_link_bar = s3d.at(sliding_bar_body(f"{name}", z=50.8, ry=90), on=frame)
    s3d.joint(f"{name}_spin", roller_link_bar, frame, kind="continuous")
    return roller_link_bar


def clamp_housing_body():
    housing_block_1 = block("housing_block_1")
    housing_block_1 = s3d.transform(housing_block_1, x=-50.83, y=7.92, z=50.84)
    housing_block_2 = block("housing_block_2")
    housing_block_2 = s3d.transform(housing_block_2, x=50.77, y=7.92, z=50.84)
    return s3d.group("clamp_housing", housing_block_1, housing_block_2)


def drive_gear_rotor_body(name):
    piece = gear_35_teeth(f"{name}_piece")
    piece = s3d.transform(piece, y=-0.01, z=2.54)
    return s3d.group(name, piece)


def sliding_bar_body(name, z=19.09, ry=0):
    piece = block(f"{name}_piece", 101.6, 25.4, 38.18)
    piece = s3d.transform(piece, z=z, ry=ry)
    return s3d.group(name, piece)


def roller_body(name):
    piece = roller(f"{name}_piece")
    piece = s3d.transform(piece, z=-12.7, rx=90)
    return s3d.group(name, piece)


def bracket_support_body(name):
    piece = support_bracket(f"{name}_piece")
    piece = s3d.transform(piece, x=0.57, y=-1.6, z=12.7, ry=-90, rz=163)
    return s3d.group(name, piece)


def block(name, sx=101.6, sy=101.6, sz=101.6):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def gear_35_teeth(name, d=20.31, thickness=5.08, bore_d=6.35, hub_d=8.89, face_d=15.24, pitch=4.45, teeth=35):
    gear = s3d.gear(name, teeth, d / (teeth + 2), thickness, bore=0)
    gear = s3d.at(gear, z=-thickness / 2, rz=90 + 180 / teeth)
    gear = face_recesses(gear, face_d, thickness - pitch)
    hub = s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True)
    gear = s3d.join(gear, hub)
    gear = s3d.hole(gear, bore_d)
    return gear


def face_recesses(gear, diameter, depth):
    gear = s3d.pocket(gear, s3d.circle(diameter), depth=depth, on=gear.face("top"))
    gear = s3d.pocket(gear, s3d.circle(diameter), depth=depth, on=gear.face("bottom"))
    return gear


def roller(name):
    return s3d.at(s3d.extrude(name, s3d.circle(66.5), 25.4, both=True), rx=90)


def support_bracket(name, width=25.4, depth=60.59, height=72.37):
    contour = s3d.spline(
        [
            (height * (82 - 224) / 425 * 0.957, depth * (46 - 230) / 356 * 0.953),
            (height * (141 - 224) / 425 * 0.957, depth * (105 - 230) / 356 * 0.953),
            (height * (148 - 224) / 425 * 0.957, depth * (126 - 230) / 356 * 0.953),
            (height * (137 - 224) / 425 * 0.957, depth * (150 - 230) / 356 * 0.953),
            (height * (112 - 224) / 425 * 0.957, depth * (170 - 230) / 356 * 0.953),
            (height * (44 - 224) / 425 * 0.957, depth * (210 - 230) / 356 * 0.953),
            (height * (12 - 224) / 425 * 0.957, depth * (230 - 230) / 356 * 0.953),
            (height * (103 - 224) / 425 * 0.957, depth * (267 - 230) / 356 * 0.953),
            (height * (141 - 224) / 425 * 0.957, depth * (289 - 230) / 356 * 0.953),
            (height * (165 - 224) / 425 * 0.957, depth * (320 - 230) / 356 * 0.953),
            (height * (193 - 224) / 425 * 0.957, depth * (397 - 230) / 356 * 0.953),
            (height * (202 - 224) / 425 * 0.957, depth * (402 - 230) / 356 * 0.953),
            (height * (225 - 224) / 425 * 0.957, depth * (382 - 230) / 356 * 0.953),
            (height * (332 - 224) / 425 * 0.957, depth * (289 - 230) / 356 * 0.953),
            (height * (420 - 224) / 425 * 0.957, depth * (245 - 230) / 356 * 0.953),
            (height * (437 - 224) / 425 * 0.957, depth * (228 - 230) / 356 * 0.953),
            (height * (423 - 224) / 425 * 0.957, depth * (211 - 230) / 356 * 0.953),
            (height * (360 - 224) / 425 * 0.957, depth * (167 - 230) / 356 * 0.953),
            (height * (325 - 224) / 425 * 0.957, depth * (135 - 230) / 356 * 0.953),
            (height * (313 - 224) / 425 * 0.957, depth * (104 - 230) / 356 * 0.953),
            (height * (307 - 224) / 425 * 0.957, depth * (59 - 230) / 356 * 0.953),
            (height * (302 - 224) / 425 * 0.957, depth * (52 - 230) / 356 * 0.953),
            (height * (264 - 224) / 425 * 0.957, depth * (72 - 230) / 356 * 0.953),
            (height * (224 - 224) / 425 * 0.957, depth * (81 - 230) / 356 * 0.953),
            (height * (174 - 224) / 425 * 0.957, depth * (75 - 230) / 356 * 0.953),
        ],
        closed=True,
    )
    body = s3d.extrude(name, contour, width, both=True)
    return s3d.at(body, ry=90, y=1.25)
