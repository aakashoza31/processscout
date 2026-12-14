import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
CHANNEL_LENGTH = 100.0
WALL_THICKNESS = 1.0
FLANGE_THICKNESS = 6.0
WEB_THICKNESS = 4.0
SIDE_GROOVE_WIDTH = 10.0
SIDE_GROOVE_DEPTH = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_EDGE_OFFSET = 8.0
CHAMFER_DISTANCE = 0.5

body = s3d.box("Channel", OVERALL_WIDTH, OVERALL_HEIGHT, CHANNEL_LENGTH)
cavity = s3d.box("Cavity", OVERALL_WIDTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS, CHANNEL_LENGTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)

groove_cutter_depth = SIDE_GROOVE_DEPTH + WALL_THICKNESS + CHAMFER_DISTANCE
groove = s3d.box("Side groove", groove_cutter_depth, SIDE_GROOVE_DEPTH, SIDE_GROOVE_WIDTH)
groove = s3d.at(groove, x=-OVERALL_WIDTH / 2 + groove_cutter_depth / 2, y=0, z=OVERALL_HEIGHT / 2 - SIDE_GROOVE_WIDTH / 2)
s3d.cut(body, groove)

hole_start_x = -OVERALL_WIDTH / 2 + HOLE_EDGE_OFFSET + HOLE_DIAMETER / 2
holes = s3d.ring(4, HOLE_SPACING * 1.5).move(x=hole_start_x)
s3d.hole(body, HOLE_DIAMETER, depth=CHANNEL_LENGTH + 2 * (WALL_THICKNESS + CHAMFER_DISTANCE), on=holes)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)