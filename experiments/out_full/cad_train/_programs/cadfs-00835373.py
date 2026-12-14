import sand3d as s3d

OUTER_RADIUS = 14.224
BODY_LENGTH = 31.75
FLAT_HALF_WIDTH = 12.7
AXIAL_HOLE_DIAMETER = 3.7973
CROSS_HOLE_RADIUS = 3.2512
CROSS_HOLE_HEIGHT = 22.86

body = s3d.intersect(
    s3d.cylinder("body", OUTER_RADIUS * 2, BODY_LENGTH),
    s3d.at(s3d.box("flat trimming slab", FLAT_HALF_WIDTH * 2, OUTER_RADIUS * 4, BODY_LENGTH + 2), z=-1)
)
s3d.hole(body, AXIAL_HOLE_DIAMETER)
cross_frame = s3d.Frame((0, 0, CROSS_HOLE_HEIGHT), normal=(1, 0, 0))
s3d.hole(body, CROSS_HOLE_RADIUS * 2, on=cross_frame)
