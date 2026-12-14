import sand3d as s3d

CAP_OUTER_DIAMETER = 30.0
CAP_HEIGHT = 20.0
COUNTERBORE_DIA = 4.0
COUNTERBORE_DEPTH = 5.0
FILLET_RADIUS = 2.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 2.0
RIB_SPAN = CAP_HEIGHT * 0.6
RIB_COUNT = 8
OVERLAP = 0.05

rib_radius = CAP_OUTER_DIAMETER / 2 + RIB_HEIGHT / 2 - OVERLAP
cap = s3d.at(s3d.cylinder("Cap", CAP_OUTER_DIAMETER, CAP_HEIGHT), z=RIB_SPAN / 2)
s3d.fillet(cap, FILLET_RADIUS)
s3d.hole(cap, COUNTERBORE_DIA, depth=COUNTERBORE_DEPTH, on=s3d.local(cap, z=RIB_SPAN / 2 + CAP_HEIGHT))
rib = s3d.box("Rib", RIB_HEIGHT, RIB_WIDTH, RIB_SPAN)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, rib_radius))
s3d.join(cap, ribs)