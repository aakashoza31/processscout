import sand3d as s3d

OUTER_DIAMETER = 60.0
INNER_DIAMETER = 20.0
WIDTH = 15.0
RIB_HEIGHT = 5.0
RIB_RADIUS = 2.0
RIB_COUNT = 6
CLEARANCE_HOLE_DIAMETER = 4.0
CLEARANCE_HOLE_OFFSET = 30.0
FILLET_RADIUS = 0.8

body = s3d.cylinder("body", OUTER_DIAMETER, WIDTH)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
s3d.hole(body, INNER_DIAMETER, depth=WIDTH + 2 * FILLET_RADIUS)
s3d.hole(body, CLEARANCE_HOLE_DIAMETER, depth=WIDTH + 2 * FILLET_RADIUS, on=(CLEARANCE_HOLE_OFFSET, 0))
ribs = s3d.at(s3d.cylinder("rib", 2 * RIB_RADIUS, WIDTH), on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2 - RIB_HEIGHT / 2))
s3d.join(body, ribs)