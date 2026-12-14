import sand3d as s3d

KNOB_RADIUS = 35.0
KNOB_HEIGHT = 20.0
INDICATOR_RADIUS = 10.0
INDICATOR_DEPTH = 5.0
SET_SCREW_DIA = 4.0
COUNTERBORE_DIA = 8.0
COUNTERBORE_DEPTH = 4.0
FILLET_RADIUS = 2.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 20.0

knob = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
shaft = s3d.at(s3d.cylinder("shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=KNOB_HEIGHT)
s3d.join(knob, shaft)
indicator_x = KNOB_RADIUS - INDICATOR_RADIUS - 5
indicator_tool = s3d.at(s3d.cylinder("indicator tool", 2 * INDICATOR_RADIUS, INDICATOR_DEPTH), x=indicator_x, z=KNOB_HEIGHT + SHAFT_HEIGHT - INDICATOR_DEPTH)
s3d.cut(knob, indicator_tool)
s3d.hole(knob, SET_SCREW_DIA, on=(KNOB_RADIUS / 2, 0))
s3d.hole(knob, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0), (-MOUNT_HOLE_OFFSET, 0)])
s3d.fillet(knob, FILLET_RADIUS, edges="bottom")