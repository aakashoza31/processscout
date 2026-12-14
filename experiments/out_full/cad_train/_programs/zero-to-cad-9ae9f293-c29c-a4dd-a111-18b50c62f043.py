import sand3d as s3d

OUTER_DIAMETER = 70.0
INNER_DIAMETER = 30.0
CAP_HEIGHT = 30.0
THROAT_HEIGHT = 15.0
THROAT_DIAMETER = 20.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 10.0
HOLE_DEPTH = THROAT_HEIGHT + 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 5.0
RIB_COUNT = 4

cap = s3d.cylinder("Cap", OUTER_DIAMETER, CAP_HEIGHT)
cavity = s3d.loft("Tapered cavity", s3d.at(s3d.circle(INNER_DIAMETER), z=0), s3d.at(s3d.circle(THROAT_DIAMETER), z=THROAT_HEIGHT))
s3d.cut(cap, cavity)
s3d.fillet(cap, FILLET_RADIUS, edges="top")
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_DIAMETER / 2))
s3d.join(cap, ribs)
s3d.hole(cap, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, CAP_HEIGHT)))