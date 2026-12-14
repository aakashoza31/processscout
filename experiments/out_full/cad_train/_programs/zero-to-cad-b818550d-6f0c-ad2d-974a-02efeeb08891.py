import sand3d as s3d

OUTER_RADIUS = 45.0
BASE_THICKNESS = 8.0
WALL_THICKNESS = 2.0
NOTCH_WIDTH = 12.0
NOTCH_DEPTH = 6.0
NOTCH_CENTER_OFFSET = OUTER_RADIUS - NOTCH_WIDTH / 2 - 2.0
HOLE_DIAMETER = 4.0
HOLE_COUNT = 8
HOLE_CENTER_RADIUS = OUTER_RADIUS - WALL_THICKNESS / 2
CHAMFER_SIZE = 0.5

body = s3d.cylinder("Hollow circular plate", OUTER_RADIUS * 2, BASE_THICKNESS)
cavity_height = BASE_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.at(s3d.cylinder("enclosed cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, cavity_height), z=WALL_THICKNESS)
body = s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CENTER_RADIUS))