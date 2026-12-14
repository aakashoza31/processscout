import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 8.0
FRAME_HEIGHT = 4.0
STAR_OUTER_RADIUS = 38.0
STAR_INNER_RADIUS = 28.0
STAR_POINTS = 5
COUNTERSINK_DIAMETER = 5.0
COUNTERSINK_DEPTH = 2.5
HOLE_DIAMETER = 2.0
HOLE_CIRCLE_RADIUS = 25.0
HOLE_COUNT = 12
EDGE_CHAMFER = 0.5

# Angular-order star vertices, rounded to 0.01 mm; alternate outer and inner radii.
STAR_OUTLINE = [(38.00, 0.00), (22.65, 16.46), (11.74, 36.14), (-8.65, 26.63), (-30.73, 22.33), (-28.00, 0.00), (-30.73, -22.33), (-8.65, -26.63), (11.74, -36.14), (22.65, -16.46)]
base = s3d.cylinder("base", BASE_RADIUS * 2, BASE_HEIGHT)
star = s3d.extrude("star frame", s3d.poly(STAR_OUTLINE, chamfer=EDGE_CHAMFER), FRAME_HEIGHT, on=s3d.Frame((0, 0, BASE_HEIGHT)))
base = s3d.join(base, star)
frames = s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS)
s3d.hole(base, HOLE_DIAMETER, on=frames)
s3d.hole(base, COUNTERSINK_DIAMETER, depth=COUNTERSINK_DEPTH, on=frames.move(z=BASE_HEIGHT + FRAME_HEIGHT - COUNTERSINK_DEPTH))
base = s3d.at(base, x=-3.493)