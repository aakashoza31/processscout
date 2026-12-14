import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 50.0
OVERALL_HEIGHT = 30.0
WALL_THICKNESS = 1.0
FRONT_CHAMFER = 0.8
RIB_HEIGHT = 5.0
RIB_THICKNESS = 2.0
INSERT_HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 6.0
INSERT_DEPTH = 8.0
PATTERN_ROWS = 2
PATTERN_COLS = 3
SPACING_X = 20.0
SPACING_Y = 15.0

inner_length = OVERALL_LENGTH - 2 * WALL_THICKNESS
inner_width = OVERALL_WIDTH - 2 * WALL_THICKNESS
inner_height = OVERALL_HEIGHT - 2 * WALL_THICKNESS
rib_length = OVERALL_WIDTH - 2 * WALL_THICKNESS
countersink_depth = COUNTERSINK_DIAMETER / 2 - INSERT_HOLE_DIAMETER / 2
hole_cutter_depth = INSERT_DEPTH + WALL_THICKNESS

body = s3d.box("body", OVERALL_LENGTH, OVERALL_WIDTH, OVERALL_HEIGHT)
s3d.chamfer(body, FRONT_CHAMFER, angle=30.0)
cavity = s3d.at(s3d.box("cavity", inner_length, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(body, cavity)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_length, RIB_HEIGHT), x=OVERALL_LENGTH / 2 - WALL_THICKNESS - RIB_THICKNESS / 2)
s3d.join(body, rib)
front = s3d.Frame((0, -OVERALL_WIDTH / 2, OVERALL_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1))
frames = s3d.grid(PATTERN_COLS, PATTERN_ROWS, SPACING_X, SPACING_Y, on=front)
hole_tool = s3d.cylinder("hole_tool", INSERT_HOLE_DIAMETER, hole_cutter_depth)
s3d.cut(body, s3d.at(hole_tool, on=frames))
sink_tool = s3d.cone("sink_tool", COUNTERSINK_DIAMETER, countersink_depth, d2=INSERT_HOLE_DIAMETER)
s3d.cut(body, s3d.at(sink_tool, on=frames))