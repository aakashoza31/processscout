import sand3d as s3d

INNER_RADIUS = 30
WALL_THICKNESS = 5
OUTER_RADIUS = INNER_RADIUS + WALL_THICKNESS
LENGTH = 80
LIP_THICKNESS = 2
LIP_HEIGHT = 6
CHAMFER = 0.8
INSERT_DIA = 5
INSERT_DEPTH = 10

body = s3d.tube("WallMountClip", OUTER_RADIUS * 2, INNER_RADIUS * 2, LENGTH)
lip = s3d.at(s3d.cylinder("SnapFitLip", (OUTER_RADIUS + LIP_THICKNESS) * 2, LIP_HEIGHT), z=LENGTH - LIP_HEIGHT)
s3d.join(body, lip)

# Radial holes lie on the +X wall, at the two source heights.
radial_start = OUTER_RADIUS - WALL_THICKNESS / 2
hole_depth = WALL_THICKNESS + 0.2
insert_length = WALL_THICKNESS + 0.1
for z_pos in (20, 60):
    frame = s3d.Frame((radial_start, 0, z_pos), normal=(1, 0, 0), up=(0, 0, 1))
    s3d.hole(body, INSERT_DIA, depth=hole_depth, on=frame)
    insert = s3d.at(s3d.cylinder("ThreadedInsert", INSERT_DIA, insert_length), x=radial_start, z=z_pos, ry=90)
    s3d.join(body, insert)

s3d.chamfer(body, CHAMFER, angle=20)