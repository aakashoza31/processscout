import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_LENGTH = 30.0
WALL_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0
HOLE_DIAMETER = 5.0
COUNTERSINK_ANGLE = 82.0
HOLE_PATTERN_RADIUS = 25.0
HOLE_COUNT = 6
CHAMFER_SIZE = 0.8

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
body = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, CAP_LENGTH + 2), z=-1)
s3d.cut(body, cavity)
rib_radius = inner_radius + RIB_HEIGHT
rib = s3d.at(s3d.cylinder("Rib", rib_radius * 2, RIB_WIDTH), z=CAP_LENGTH - RIB_WIDTH)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, depth=RIB_WIDTH + 2, on=s3d.ring(HOLE_COUNT, HOLE_PATTERN_RADIUS).move(z=CAP_LENGTH))
s3d.chamfer(body, CHAMFER_SIZE)