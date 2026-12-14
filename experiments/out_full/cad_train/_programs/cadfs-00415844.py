import sand3d as s3d

OUTER_WIDTH = 35.0
OUTER_DEPTH = 20.0
THICKNESS = 5.0
LONG_SLOT_WIDTH = 30.0
LONG_SLOT_DEPTH = 5.0
LONG_SLOT_CENTER_Y = -3.5
CROSS_SLOT_WIDTH = 6.0
CROSS_SLOT_DEPTH = 6.0
CROSS_SLOT_CENTER_Y = 2.0
FILLET_RADIUS = 2.5
FILLET_SEGMENTS = 6

body = s3d.extrude("Body", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), THICKNESS)
long_opening = s3d.extrude("long opening", s3d.rect(LONG_SLOT_WIDTH, LONG_SLOT_DEPTH), THICKNESS * 2)
s3d.at(long_opening, y=LONG_SLOT_CENTER_Y, z=-THICKNESS / 2)
s3d.cut(body, long_opening)
cross_opening = s3d.extrude("cross opening", s3d.rect(CROSS_SLOT_WIDTH, CROSS_SLOT_DEPTH), THICKNESS * 2)
s3d.at(cross_opening, y=CROSS_SLOT_CENTER_Y, z=-THICKNESS / 2)
s3d.cut(body, cross_opening)
s3d.fillet(body, FILLET_RADIUS, edges="top")