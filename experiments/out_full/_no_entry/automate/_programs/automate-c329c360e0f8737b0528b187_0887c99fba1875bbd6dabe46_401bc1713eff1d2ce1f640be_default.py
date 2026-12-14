import sand3d as s3d


def sliding_lid_box():
    base = base_body()
    lid = sliding_lid(base, "lid", y=-26.96, z=101.14)
    return s3d.assembly("sliding_lid_box", base, lid)


def sliding_lid(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    lid = s3d.at(lid_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", lid, frame, kind="prismatic", range=(-101.1, 0))
    return lid


def base_body():
    long_wall_liner_1 = s3d.transform(
        block("long_wall_liner_1", 146.05, 1.59, 25.4), x=0, y=24.51, z=15.88, rx=0, ry=0, rz=0
    )
    end_wall_1 = s3d.transform(end_wall("end_wall_1"), x=74.61, y=-0.1, z=14.29, rx=0, ry=0, rz=0)
    bottom_panel_1 = s3d.transform(block("bottom_panel_1", 152.4, 57.15, 3.18), x=0, y=-0.1, z=1.59, rx=0, ry=0, rz=0)
    long_wall_liner_2 = s3d.transform(
        block("long_wall_liner_2", 146.05, 1.59, 25.4), x=0, y=-24.71, z=15.88, rx=0, ry=0, rz=0
    )
    long_wall_1 = s3d.transform(long_wall("long_wall_1"), x=0, y=26.89, z=14.29, rx=0, ry=0, rz=180)
    end_wall_liner_1 = s3d.transform(
        block("end_wall_liner_1", 1.59, 47.63, 25.4), x=72.23, y=-0.1, z=15.88, rx=0, ry=0, rz=0
    )
    end_wall_2 = s3d.transform(end_wall("end_wall_2"), x=-74.61, y=-0.1, z=14.29, rx=0, ry=0, rz=180)
    long_wall_2 = s3d.transform(long_wall("long_wall_2"), x=0, y=-27.09, z=14.29, rx=0, ry=0, rz=0)
    end_wall_liner_2 = s3d.transform(
        block("end_wall_liner_2", 1.59, 47.63, 25.4), x=-72.23, y=-0.1, z=15.87, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "base_body",
        long_wall_liner_1,
        end_wall_1,
        bottom_panel_1,
        long_wall_liner_2,
        long_wall_1,
        end_wall_liner_1,
        end_wall_2,
        long_wall_2,
        end_wall_liner_2,
    )


def lid_body(name):
    lid_lid_long_rail_1 = s3d.transform(
        block(f"{name}_lid_long_rail_1", 152.4, 3.18, 9.53), x=0, y=0, z=4.76, rx=0, ry=0, rz=0
    )
    lid_lid_end_rail_1 = s3d.transform(
        block(f"{name}_lid_end_rail_1", 3.18, 50.8, 9.53), x=74.61, y=26.99, z=4.76, rx=0, ry=0, rz=0
    )
    lid_bottom_panel = s3d.transform(
        block(f"{name}_bottom_panel", 152.4, 57.15, 3.18), x=0, y=26.99, z=11.11, rx=0, ry=0, rz=0
    )
    lid_lid_long_rail_2 = s3d.transform(
        block(f"{name}_lid_long_rail_2", 152.4, 3.18, 9.53), x=0, y=53.97, z=4.76, rx=0, ry=0, rz=0
    )
    lid_lid_end_rail_2 = s3d.transform(
        block(f"{name}_lid_end_rail_2", 3.18, 50.8, 9.53), x=-74.61, y=26.99, z=4.76, rx=0, ry=0, rz=0
    )
    return s3d.group(
        name, lid_lid_long_rail_1, lid_lid_end_rail_1, lid_bottom_panel, lid_lid_long_rail_2, lid_lid_end_rail_2
    )


def block(name, sx, sy, sz):
    return s3d.extrude(name, s3d.rect(sx, sy), sz, both=True)


def end_wall(name, thickness=3.18, length=50.8, height=22.23):
    plate = s3d.extrude(name, s3d.rect(length, height), thickness, both=True)
    return s3d.at(plate, rx=90, rz=90)


def long_wall(name, length=152.4, thickness=3.175, height=22.23):
    wall = s3d.extrude(name, s3d.rect(length, thickness), height, both=True)
    return wall
