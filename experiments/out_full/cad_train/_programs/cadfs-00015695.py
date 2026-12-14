import sand3d as s3d
OUTER_WIDTH = 25.4
INNER_WIDTH = 22.225
TUBE_LENGTH = 304.8
HOLE_RADIUS = 1.7272
HOLE_DIAMETER = 2 * HOLE_RADIUS
WALL = (OUTER_WIDTH - INNER_WIDTH) / 2
HOLE_Z1 = 4.7625
HOLE_Z2 = 23.8125
HOLE_Z3 = 280.9875
HOLE_Z4 = 300.0375

tube = s3d.extrude("SquareTube", s3d.rect(OUTER_WIDTH, OUTER_WIDTH), TUBE_LENGTH)
s3d.pocket(tube, s3d.rect(INNER_WIDTH, INNER_WIDTH), depth=TUBE_LENGTH + OUTER_WIDTH, on=tube.face("top"))
# Through holes across both opposing X walls at the four specified heights.
s3d.hole(tube, HOLE_DIAMETER, on=[s3d.Frame((0, 0, HOLE_Z1), (1, 0, 0)), s3d.Frame((0, 0, HOLE_Z2), (1, 0, 0)), s3d.Frame((0, 0, HOLE_Z3), (1, 0, 0)), s3d.Frame((0, 0, HOLE_Z4), (1, 0, 0))])