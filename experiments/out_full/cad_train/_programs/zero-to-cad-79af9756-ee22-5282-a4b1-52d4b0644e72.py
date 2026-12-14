import sand3d as s3d

OUTER_RADIUS = 30.0
INNER_RADIUS = 20.0
THICKNESS = 6.0
RIDGE_WIDTH = 2.0
RIDGE_HEIGHT = 2.0
CHAMFER_DISTANCE = 0.8
HOLE_COUNT = 8
HOLE_DIAMETER = 2.0
HOLE_OFFSET = 2.0

base = s3d.extrude("base", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
ridge = s3d.at(s3d.extrude("ridge", s3d.circle((INNER_RADIUS + RIDGE_WIDTH) * 2), RIDGE_HEIGHT), z=THICKNESS)
s3d.join(base, ridge)
s3d.cut(base, s3d.cylinder("inner_cut", INNER_RADIUS * 2, THICKNESS))
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, INNER_RADIUS - HOLE_OFFSET, on=s3d.Frame((0, 0, THICKNESS + RIDGE_HEIGHT))))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")