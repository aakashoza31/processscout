import sand3d as s3d
import math

OUTER_RADIUS = 15.0
HEIGHT = 40.0
TAB_WIDTH = 8.0
TAB_HEIGHT = 20.0
TOP_FILLET_RADIUS = 3.0
BOTTOM_HOLE_DIA = 5.0
BOTTOM_CSK_DIA = 10.0
BOTTOM_CSK_ANGLE = 82.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 15.0
SLOT_DEPTH = 5.0

body = s3d.cylinder("body", OUTER_RADIUS * 2, HEIGHT)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_WIDTH, TAB_HEIGHT, r=TOP_FILLET_RADIUS), HEIGHT), x=15)
s3d.join(body, tab)
s3d.transform(body, x=-2.02)
s3d.hole(body, BOTTOM_HOLE_DIA, csk=(BOTTOM_CSK_DIA, BOTTOM_CSK_ANGLE), on=body.face("bottom"))
slot = s3d.at(s3d.box("slot cutter", SLOT_DEPTH + OUTER_RADIUS, SLOT_WIDTH, SLOT_HEIGHT), x=14.5, y=7.5, z=12.5)
s3d.cut(body, slot)