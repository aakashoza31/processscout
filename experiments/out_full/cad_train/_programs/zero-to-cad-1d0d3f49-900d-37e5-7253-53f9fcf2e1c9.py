import sand3d as s3d

TUBE_LENGTH = 80.0
OUTER_WIDTH = 30.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 1.0
CHAMFER_DISTANCE = 0.5
NOTCH_WIDTH = 5.0
NOTCH_HEIGHT = 6.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_COUNT = 4

half_width = OUTER_WIDTH / 2
half_height = OUTER_HEIGHT / 2
notch_start = half_height - NOTCH_HEIGHT / 2
notch_end = half_height + NOTCH_HEIGHT / 2
notch_inner = half_width - NOTCH_WIDTH
body = s3d.revolve("body", s3d.poly([(0, 0), (half_width, 0), (half_width, notch_start), (notch_inner, notch_start), (notch_inner, notch_end), (half_width, notch_end), (half_width, OUTER_HEIGHT), (0, OUTER_HEIGHT)], chamfer=CHAMFER_DISTANCE))
cavity = s3d.revolve("cavity", [(0, WALL_THICKNESS), (half_width - WALL_THICKNESS, WALL_THICKNESS), (half_width - WALL_THICKNESS, notch_start + WALL_THICKNESS), (notch_inner + WALL_THICKNESS, notch_start + WALL_THICKNESS), (notch_inner + WALL_THICKNESS, notch_end - WALL_THICKNESS), (half_width - WALL_THICKNESS, notch_end - WALL_THICKNESS), (half_width - WALL_THICKNESS, OUTER_HEIGHT - WALL_THICKNESS), (0, OUTER_HEIGHT - WALL_THICKNESS)])
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, depth=WALL_THICKNESS * 2, on=s3d.Frame((half_width, 0, HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)))