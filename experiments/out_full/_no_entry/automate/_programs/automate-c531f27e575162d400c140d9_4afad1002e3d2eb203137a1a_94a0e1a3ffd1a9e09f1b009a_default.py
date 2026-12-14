import sand3d as s3d


def foosball_table():
    part_d = part_d_body()
    rod_carriage = sliding_spinning_rod_carriage(part_d, "rod_carriage", x=-583.57, y=403.77, z=911.04, rx=-90)
    bearing_carriage = carriage(part_d, "bearing_carriage", x=393.5, y=1033.21, z=1016.54, rx=90, ry=28.28, rz=180)
    opposite_rod_carriage = sliding_spinning_rod_carriage(
        part_d, "opposite_rod_carriage", x=-583.57, y=-753.15, z=911.04, rx=-90, range=(0, 1292.7)
    )
    return s3d.assembly("foosball_table", part_d, rod_carriage, bearing_carriage, opposite_rod_carriage)


def sliding_spinning_rod_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(-246.6, 135.8)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rod_carriage = s3d.at(rod_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", rod_carriage, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", rod_carriage, frame, kind="continuous")
    return rod_carriage


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    bearing_carriage = s3d.at(bearing_carriage_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", bearing_carriage, frame, kind="prismatic", range=(-1419.2, 194.1))
    s3d.joint(f"{name}_spin", bearing_carriage, frame, kind="continuous")
    return bearing_carriage


def part_d_body():
    game_rod_1 = s3d.transform(game_rod("game_rod_1"), x=253.1, y=365.34, z=995.19, rz=5)
    game_rod_2 = s3d.transform(game_rod("game_rod_2"), x=1.97, y=646.34, z=808.54)
    game_rod_4 = s3d.transform(game_rod("game_rod_4"), x=394.92, y=646.34, z=1006.5)
    table_leg_1 = s3d.transform(block("table_leg_1", 95, 35.59, 800), x=700.47, y=-85.87, z=400.04)
    end_rail_1 = s3d.transform(block("end_rail_1", 1000, 17, 220), x=-756.53, y=396.34, z=848.15, rz=90)
    playing_surface = s3d.transform(block("playing_surface", 1500, 1000, 17), x=1.97, y=396.34, z=808.54)
    end_rail_2 = s3d.transform(block("end_rail_2", 1000, 17, 220), x=756.47, y=396.34, z=848.15, rz=90)
    table_leg_2 = s3d.transform(block("table_leg_2", 95, 35.59, 800), x=-700.53, y=878.54, z=400.04)
    game_rod_5 = s3d.transform(game_rod("game_rod_5"), x=-59.14, y=261.85, z=902.44, rz=5)
    side_rail_1 = s3d.transform(block("side_rail_1", 1530, 17, 220), x=-0.03, y=904.84, z=848.15)
    game_rod_6 = s3d.transform(game_rod("game_rod_6"), x=89.31, y=351.01, z=984.86, rz=5)
    game_rod_7 = s3d.transform(game_rod("game_rod_7"), x=393.5, y=646.34, z=1016.54)
    rod_bearing_1 = s3d.transform(rod_bearing("rod_bearing_1"), x=-583.57, y=438.27, z=887.04, rz=90)
    table_leg_3 = s3d.transform(block("table_leg_3", 95, 35.59, 800), x=-700.53, y=-85.87, z=400.04)
    side_rail_2 = s3d.transform(block("side_rail_2", 1530, 17, 220), x=-0.03, y=-112.16, z=848.15)
    table_leg_4 = s3d.transform(block("table_leg_4", 95, 35.59, 800), x=700.47, y=878.54, z=400.04)
    return s3d.group(
        "part_d_body",
        game_rod_1,
        game_rod_2,
        game_rod_4,
        table_leg_1,
        end_rail_1,
        playing_surface,
        end_rail_2,
        table_leg_2,
        game_rod_5,
        side_rail_1,
        game_rod_6,
        game_rod_7,
        rod_bearing_1,
        table_leg_3,
        side_rail_2,
        table_leg_4,
    )


def rod_carriage_body(name):
    piece = s3d.transform(game_rod(f"{name}_piece"), y=0, z=106.79, rx=90)
    return s3d.group(name, piece)


def bearing_carriage_body(name):
    piece = s3d.transform(rod_bearing(f"{name}_piece"), y=-24, z=34.5, ry=90, rz=90)
    return s3d.group(name, piece)


def game_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(8.0), 1300.0, both=True), rx=90)


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def rod_bearing(name, w=69, d=42.11, h=130, bore_d=8, bore_z=24):
    block = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    s3d.hole(block, bore_d, on=s3d.Frame(origin=(-w / 2, 0, bore_z), normal=(1, 0, 0)))
    return block
