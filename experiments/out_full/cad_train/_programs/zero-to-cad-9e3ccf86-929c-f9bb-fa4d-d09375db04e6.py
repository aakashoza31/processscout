import sand3d as s3d

OUTER_DIAMETER = 80
THICKNESS = 12
PIN_HOLE_DIAMETER = 5
GROOVE_WIDTH = 8
GROOVE_DEPTH = 4
RIB_HEIGHT = 4
RIB_WIDTH = 6
RIB_COUNT = 12
FILLET_RADIUS = 0.5
OVERLAP = 0.2

part = s3d.at(s3d.cylinder("Part", OUTER_DIAMETER, THICKNESS), z=THICKNESS / 2)
s3d.pocket(part, s3d.circle(OUTER_DIAMETER - GROOVE_WIDTH), depth=GROOVE_DEPTH, on=part.face("top"))
s3d.hole(part, PIN_HOLE_DIAMETER)
rib_radius = OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - OVERLAP
ribs = s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, THICKNESS), on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(part, ribs)
s3d.fillet(part, FILLET_RADIUS, edges="top")