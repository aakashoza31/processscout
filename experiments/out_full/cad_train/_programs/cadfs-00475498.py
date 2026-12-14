import sand3d as s3d

OUTER_WIDTH = 76.2
OUTER_DEPTH = 56.33
OUTER_HEIGHT = 50.8
WALL_LEFT = 7.89
WALL_RIGHT = OUTER_WIDTH - 69.12
WALL_FRONT = 4.35
WALL_BACK = OUTER_DEPTH - 51.16
FLOOR_THICKNESS = 7.62
HOLE_RADIUS = 1.524
HOLE_DEPTH = OUTER_WIDTH + 2.0
HOLE_DIAMETER = 2 * HOLE_RADIUS

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
cavity_width = OUTER_WIDTH - WALL_LEFT - WALL_RIGHT
cavity_depth = OUTER_DEPTH - WALL_FRONT - WALL_BACK
cavity = s3d.at(s3d.box("Cavity", cavity_width, cavity_depth, OUTER_HEIGHT - FLOOR_THICKNESS + 1.0), x=(WALL_LEFT - WALL_RIGHT) / 2, y=(WALL_FRONT - WALL_BACK) / 2, z=FLOOR_THICKNESS)
s3d.cut(body, cavity)
hole_y_positions = [OUTER_DEPTH - 44.9, OUTER_DEPTH - 13.61]
hole_z_positions = [18.51, 40.01]
for y in hole_y_positions:
    for z in hole_z_positions:
        frame = s3d.Frame((-OUTER_WIDTH / 2, y - OUTER_DEPTH / 2, z), normal=(1, 0, 0), up=(0, 0, 1))
        s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=frame)