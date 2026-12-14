import sand3d as s3d

PIN_LENGTH = 70.0
SHAFT_DIA = 12.0
HEAD_DIA = 20.0
HEAD_HEIGHT = 15.0
RECESS_WIDTH = 8.0
RECESS_DEPTH = 2.5
FILLET_RADIUS = 1.5
SET_SCREW_HOLE_DIA = 3.0
SET_SCREW_OFFSET = 10.0

shaft_height = PIN_LENGTH - HEAD_HEIGHT
cutter_extra = 1.0
cutter_depth = RECESS_DEPTH + cutter_extra
cutter_bottom = PIN_LENGTH - RECESS_DEPTH - cutter_depth / 2
pin = s3d.extrude("Pin", s3d.circle(SHAFT_DIA), shaft_height)
head = s3d.at(s3d.extrude("Head", s3d.circle(HEAD_DIA), HEAD_HEIGHT), z=shaft_height)
s3d.join(pin, head)
s3d.fillet(pin, FILLET_RADIUS, edges="all")
slot_x = s3d.at(s3d.extrude("Recess cutter X", s3d.rect(RECESS_WIDTH, HEAD_DIA), cutter_depth), z=cutter_bottom)
slot_y = s3d.at(s3d.extrude("Recess cutter Y", s3d.rect(HEAD_DIA, RECESS_WIDTH), cutter_depth), z=cutter_bottom)
s3d.cut(pin, slot_x, slot_y)
s3d.hole(pin, SET_SCREW_HOLE_DIA, depth=PIN_LENGTH)