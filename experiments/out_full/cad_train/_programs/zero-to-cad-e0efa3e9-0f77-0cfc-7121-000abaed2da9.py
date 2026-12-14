import sand3d as s3d

BODY_OUTER_DIA = 30.0
BODY_INNER_DIA = 20.0
BODY_LENGTH = 40.0
FLANGE_THICKNESS = 8.0
FLANGE_EXTRA = 10.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 2.0
RIB_COUNT = 8
VENT_HOLE_DIA = 6.0
EDGE_FILLET_RADIUS = 0.5

body = s3d.extrude("body", s3d.circle(BODY_OUTER_DIA), BODY_LENGTH)
s3d.hole(body, BODY_INNER_DIA)
flange = s3d.at(s3d.extrude("flange", s3d.circle(BODY_OUTER_DIA + 2 * FLANGE_EXTRA), FLANGE_THICKNESS), z=BODY_LENGTH)
s3d.join(body, flange)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, FLANGE_EXTRA), RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, BODY_OUTER_DIA / 2 + FLANGE_EXTRA / 2), z=BODY_LENGTH + FLANGE_THICKNESS)
s3d.join(body, ribs)
s3d.hole(body, VENT_HOLE_DIA)
s3d.soften(body, EDGE_FILLET_RADIUS, angle=1)