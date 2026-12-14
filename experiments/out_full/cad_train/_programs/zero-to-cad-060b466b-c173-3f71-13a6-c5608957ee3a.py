import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 8.0
BOSS_HEIGHT = 10.0
STAR_POINTS = 5
STAR_OUTER_RADIUS = 15.0
STAR_INNER_RADIUS = 8.0
CHAMFER_DIM = 2.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 30.0
EDGE_CHAMFER = 0.5

# Explicit vertices of the five-point star, alternating outer and inner radii.
STAR_OUTLINE = [(15, 0), (6.47, 4.70), (4.64, 14.27), (-2.47, 7.61), (-12.14, 8.82), (-8, 0), (-12.14, -8.82), (-2.47, -7.61), (4.64, -14.27), (6.47, -4.70)]

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
star = s3d.extrude("star", s3d.poly(STAR_OUTLINE), BOSS_HEIGHT - CHAMFER_DIM)
s3d.at(star, z=PLATE_THICKNESS)
top = s3d.extrude("star_top", s3d.offset(s3d.poly(STAR_OUTLINE), -CHAMFER_DIM), CHAMFER_DIM)
s3d.at(top, z=PLATE_THICKNESS + BOSS_HEIGHT - CHAMFER_DIM)
s3d.join(plate, star, top)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))