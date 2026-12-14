import sand3d as s3d

SHAFT_DIAMETER = 20.0
COLLAR_OUTER_DIAMETER = 40.0
COLLAR_LENGTH = 30.0
BASE_THICKNESS = 6.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 2.0
FILLET_RADIUS = 1.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_OFFSET = 12.0

base = s3d.cylinder("Part", COLLAR_OUTER_DIAMETER + 20, BASE_THICKNESS)
collar = s3d.at(s3d.cylinder("Collar", COLLAR_OUTER_DIAMETER, COLLAR_LENGTH), z=BASE_THICKNESS)
part = s3d.join(base, collar)
s3d.hole(part, SHAFT_DIAMETER)
groove_outer = s3d.at(s3d.cylinder("Groove outer", COLLAR_OUTER_DIAMETER, GROOVE_WIDTH), z=BASE_THICKNESS + (COLLAR_LENGTH - GROOVE_WIDTH) / 2)
groove_inner = s3d.at(s3d.cylinder("Groove inner", COLLAR_OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH), z=BASE_THICKNESS + (COLLAR_LENGTH - GROOVE_WIDTH) / 2)
s3d.cut(groove_outer, groove_inner)
s3d.cut(part, groove_outer)
s3d.fillet(part, FILLET_RADIUS, edges="top")
s3d.hole(part, MOUNTING_HOLE_DIAMETER, on=s3d.ring(4, MOUNTING_HOLE_OFFSET, start=0))