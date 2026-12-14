import sand3d as s3d

CAP_OUTER_RADIUS = 30
CAP_INNER_RADIUS = 25
CAP_HEIGHT = 40
LIP_HEIGHT = 5
LIP_THICKNESS = 7
RIB_COUNT = 8
RIB_HEIGHT = 8
RIB_THICKNESS = 2
CHAMFER_LENGTH = 1
VENT_DIAMETER = 8
SEAL_GROOVE_DEPTH = 2
SEAL_GROOVE_RADIUS = CAP_INNER_RADIUS - 3

BODY_HEIGHT = CAP_HEIGHT - LIP_HEIGHT
FLANGE_RADIUS = CAP_OUTER_RADIUS + LIP_THICKNESS
RIB_RADIUS = CAP_OUTER_RADIUS - (CAP_OUTER_RADIUS - CAP_INNER_RADIUS) / 2
VENT_RADIUS = VENT_DIAMETER / 2

cap = s3d.cylinder("cap", CAP_OUTER_RADIUS * 2, BODY_HEIGHT)
lip = s3d.at(s3d.cylinder("upper_lip", FLANGE_RADIUS * 2, LIP_HEIGHT), z=BODY_HEIGHT)
cap = s3d.join(cap, lip)
s3d.chamfer(cap, CHAMFER_LENGTH, angle=30, edges="top")
cavity = s3d.at(s3d.cylinder("inner_cavity", CAP_INNER_RADIUS * 2, BODY_HEIGHT + LIP_HEIGHT), z=-LIP_HEIGHT)
cap = s3d.cut(cap, cavity)
s3d.hole(cap, VENT_DIAMETER)
s3d.pocket(cap, s3d.circle(SEAL_GROOVE_RADIUS * 2), depth=SEAL_GROOVE_DEPTH, on=cap.face("top"))
ribs = s3d.at(s3d.box("radial_rib", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), z=CAP_HEIGHT)
ribs = s3d.at(ribs, on=s3d.ring(RIB_COUNT, RIB_RADIUS))
cap = s3d.join(cap, ribs)