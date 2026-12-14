import sand3d as s3d


def perforated_rod_rack():
    rail_and_fixed_rods = rail_and_fixed_rods_body()
    turning_rod_and_collar = roller_rod(rail_and_fixed_rods, "turning_rod_and_collar", x=-182.99, y=0.03, z=0.02)
    return s3d.assembly("perforated_rod_rack", rail_and_fixed_rods, turning_rod_and_collar)


def roller_rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(turning_rod_and_collar_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def rail_and_fixed_rods_body():
    perforated_rail_piece = s3d.transform(
        perforated_rail_part("rail_and_fixed_rods_perforated_rail"), x=0.01, y=0.03, z=3.02
    )
    roller_collar_2 = s3d.transform(
        roller_collar_part("rail_and_fixed_rods_roller_collar_2"), x=183.01, y=0.03, z=30.02
    )
    upright_rod_2 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_2"), x=-60.99, y=0.03, z=80.02)
    upright_rod_3 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_3"), x=183.01, y=0.03, z=80.02)
    upright_rod_4 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_4"), x=30.51, y=0.03, z=80.02)
    upright_rod_5 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_5"), x=-121.99, y=0.03, z=80.02)
    upright_rod_6 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_6"), x=152.51, y=0.03, z=80.02)
    upright_rod_7 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_7"), x=-91.49, y=0.03, z=80.02)
    upright_rod_8 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_8"), x=-30.49, y=0.03, z=80.02)
    upright_rod_9 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_9"), x=91.51, y=0.03, z=80.02)
    roller_collar_3 = s3d.transform(
        roller_collar_part("rail_and_fixed_rods_roller_collar_3"), x=122.01, y=0.03, z=30.02
    )
    upright_rod_10 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_10"), x=0.01, y=0.03, z=80.02)
    upright_rod_11 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_11"), x=-152.49, y=0.03, z=80.02)
    upright_rod_12 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_12"), x=122.01, y=0.03, z=80.02)
    upright_rod_13 = s3d.transform(upright_rod_part("rail_and_fixed_rods_upright_rod_13"), x=61.01, y=0.03, z=80.02)
    roller_collar_4 = s3d.transform(
        roller_collar_part("rail_and_fixed_rods_roller_collar_4"), x=-121.99, y=0.03, z=30.02
    )
    return s3d.group(
        "rail_and_fixed_rods",
        perforated_rail_piece,
        roller_collar_2,
        upright_rod_2,
        upright_rod_3,
        upright_rod_4,
        upright_rod_5,
        upright_rod_6,
        upright_rod_7,
        upright_rod_8,
        upright_rod_9,
        roller_collar_3,
        upright_rod_10,
        upright_rod_11,
        upright_rod_12,
        upright_rod_13,
        roller_collar_4,
    )


def turning_rod_and_collar_body(name):
    rod = s3d.transform(upright_rod_part(f"{name}_upright_rod"), z=80)
    collar = s3d.transform(roller_collar_part(f"{name}_roller_collar"), z=30)
    return s3d.group(name, rod, collar)


def upright_rod_part(name):
    return s3d.extrude(name, s3d.circle(10.0), 160.0, both=True)


def perforated_rail_part(name, length=400, width=22.65, thickness=6, hole_d=10, pitch=30.5):
    rail = s3d.extrude(name, s3d.rect(length, width), thickness, both=True)
    holes = s3d.grid(13, 1, pitch)
    s3d.hole(rail, hole_d, on=holes)
    return rail


def roller_collar_part(name):
    ob = s3d.extrude(name, s3d.circle(50.0), 20.0, both=True)
    s3d.hole(ob, 10.0)
    return ob
