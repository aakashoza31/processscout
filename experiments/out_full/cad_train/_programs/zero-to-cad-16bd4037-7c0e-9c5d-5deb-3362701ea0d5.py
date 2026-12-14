import sand3d as s3d

OUTER_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
STAR_OUTER_RADIUS = 12.0
STAR_INNER_RADIUS = 6.0
STAR_POINT_COUNT = 5
STAR_HEIGHT = 4.0
HOLE_DIAMETER = 8.0
HOLE_PATTERN_RADIUS = 30.0
HOLE_COUNT = 8
RIM_CHAMFER = 1.0

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
# Rounded (0.01 mm) alternating outer and inner vertices of the five-point star.
STAR_OUTLINE = [(12.0, 0.0), (4.85, 3.53), (3.71, 11.41), (-1.85, 5.71), (-9.71, 7.05), (-6.0, 0.0), (-9.71, -7.05), (-1.85, -5.71), (3.71, -11.41), (4.85, -3.53)]
star = s3d.extrude("star", s3d.poly(STAR_OUTLINE), STAR_HEIGHT)
star = s3d.at(star, z=PLATE_THICKNESS)
s3d.join(plate, star)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS))
s3d.chamfer(plate, RIM_CHAMFER, angle=30)