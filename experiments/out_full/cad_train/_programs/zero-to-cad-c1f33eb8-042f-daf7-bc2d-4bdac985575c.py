import sand3d as s3d

OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
HEIGHT = 40.0
LID_HEIGHT = 12.0
LID_OVERLAP = 2.0
VENT_HOLE_DIAMETER = 5.0
VENT_ROWS = 4
VENT_COLS = 6
CHAMFER_DIST = 1.0
FILLET_RADIUS = 3.0

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HEIGHT)
interior = s3d.at(s3d.cylinder("Interior", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT + WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, interior)

vent_center_radius = OUTER_DIAMETER / 2 - WALL_THICKNESS / 2
vent_depth = WALL_THICKNESS * 2
for row in range(VENT_ROWS):
    z = WALL_THICKNESS + (row + 1) * (HEIGHT - 2 * WALL_THICKNESS) / (VENT_ROWS + 1)
    frames = s3d.ring(VENT_COLS, vent_center_radius).move(z=z)
    cutters = s3d.at(s3d.cylinder("Vent cutter", VENT_HOLE_DIAMETER, vent_depth), on=frames)
    s3d.cut(housing, cutters)
s3d.chamfer(housing, CHAMFER_DIST, edges="top", angle=20.0)
lid = s3d.at(s3d.cylinder("Lid", OUTER_DIAMETER + 2 * LID_OVERLAP, LID_HEIGHT), z=HEIGHT)
s3d.join(housing, lid)