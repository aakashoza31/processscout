import sand3d as s3d

CAP_WIDTH = 80
CAP_HEIGHT = 80
CAP_THICKNESS = 10
FILLET_RADIUS = 2
BOSS_DIAMETER = 40
BOSS_HEIGHT = 6
HOLE_DIAMETER = 5
HOLE_SPACING = 30
RIB_WIDTH = 5
RIB_LENGTH = 40
RIB_DEPTH = 4

cap = s3d.extrude("Cap", s3d.rect(CAP_WIDTH, CAP_HEIGHT, r=FILLET_RADIUS), CAP_THICKNESS)
s3d.hole(cap, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING, HOLE_SPACING))
s3d.pocket(cap, s3d.rect(RIB_LENGTH, RIB_WIDTH), depth=RIB_DEPTH, on=cap.face("bottom"))
s3d.pocket(cap, s3d.rect(RIB_WIDTH, RIB_LENGTH), depth=RIB_DEPTH, on=cap.face("bottom"))