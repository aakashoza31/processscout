import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
PLATE_THICKNESS = 6.0
STAR_POINTS = 5
STAR_OUTER_RADIUS = 25.0
STAR_INNER_RADIUS = 12.0
MOUNT_HOLE_DIA = 6.0
MOUNT_HOLE_OFFSET = 35.0
CHAMFER_DIST = 1.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 5.0
RIB_LENGTH = 20.0

plate = s3d.extrude("plate", s3d.circle(OUTER_DIAMETER), PLATE_THICKNESS)
s3d.hole(plate, INNER_DIAMETER)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.ring(4, MOUNT_HOLE_OFFSET))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), on=s3d.ring(4, MOUNT_HOLE_OFFSET))
s3d.join(plate, ribs)
# Five-point star outline: alternating 25 mm and 12 mm radii at 36-degree intervals, coordinates rounded to 0.01 mm.
STAR_OUTLINE = [(25, 0), (9.71, 7.05), (7.73, 23.78), (-3.71, 11.41), (-20.23, 14.69), (-12, 0), (-20.23, -14.69), (-3.71, -11.41), (7.73, -23.78), (9.71, -7.05)]
star_tool = s3d.extrude("star cutter", s3d.poly(STAR_OUTLINE), PLATE_THICKNESS)
s3d.cut(plate, star_tool)
