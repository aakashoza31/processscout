import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
FRAME_HEIGHT = 12.0
FRAME_OFFSET = 4.0
INNER_LENGTH = BASE_LENGTH - 2 * FRAME_OFFSET
INNER_WIDTH = BASE_WIDTH - 2 * FRAME_OFFSET
HOLE_DIAMETER = 6.5
FILLET_RADIUS = 0.7

result = s3d.box("Enclosure", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS + FRAME_HEIGHT)
lower_void_height = BASE_THICKNESS - WALL_THICKNESS
lower_void = s3d.at(s3d.box("Lower cavity", BASE_LENGTH - 2 * WALL_THICKNESS, BASE_WIDTH - 2 * WALL_THICKNESS, lower_void_height + WALL_THICKNESS + FILLET_RADIUS), z=WALL_THICKNESS)
s3d.cut(result, lower_void)
upper_cut_height = FRAME_HEIGHT + WALL_THICKNESS + FILLET_RADIUS
upper_void = s3d.at(s3d.box("Frame opening", INNER_LENGTH, INNER_WIDTH, upper_cut_height), z=BASE_THICKNESS + FRAME_HEIGHT / 2 - upper_cut_height / 2 + WALL_THICKNESS / 2)
s3d.cut(result, upper_void)
s3d.hole(result, HOLE_DIAMETER, on=[(-20.0, 10.0), (0.0, 10.0), (20.0, 10.0), (-27.5, 0.0), (-12.5, 0.0), (2.5, 0.0), (17.5, 0.0), (32.5, 0.0)])
s3d.hole(result, HOLE_DIAMETER, on=[(-20.0, -10.0), (0.0, -10.0), (20.0, -10.0), (-5.0, 20.0), (5.0, 20.0)])
s3d.soften(result, FILLET_RADIUS)