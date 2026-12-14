import sand3d as s3d
CAP_LENGTH = 60.0
CAP_WIDTH = 30.0
CAP_THICKNESS = 8.0
VENT_WIDTH = 12.0
VENT_HEIGHT = 5.0
INNER_FILLET_RADIUS = 1.0
HOLE_DIA = 7.0
OUTER_CHAMFER = 0.8
RIB_WIDTH = 4.0
RIB_HEIGHT = 6.0
RIB_SPACING = 15.0

cap = s3d.extrude("Cap", s3d.ellipse(CAP_LENGTH, CAP_WIDTH), CAP_THICKNESS)
vent = s3d.extrude("Vent tool", s3d.rect(VENT_WIDTH, VENT_HEIGHT, r=INNER_FILLET_RADIUS), CAP_THICKNESS + 2.0)
s3d.at(vent, x=-CAP_LENGTH / 4.0, z=-1.0)
s3d.cut(cap, vent)
s3d.hole(cap, HOLE_DIA, on=(0, 0))