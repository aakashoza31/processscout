import sand3d as s3d
KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 20.0
GROOVE_DEPTH = 3.0
GROOVE_WIDTH = 4.0
PIN_HOLE_RADIUS = 2.0
PIN_HOLE_OFFSET = 10.0
FILLET_RADIUS = 1.5

body = s3d.cylinder("Knob", KNOB_OUTER_RADIUS * 2, KNOB_HEIGHT)
groove_tool = s3d.cylinder("groove tool", (KNOB_OUTER_RADIUS - GROOVE_DEPTH) * 2, GROOVE_WIDTH)
groove_tool = s3d.at(groove_tool, z=KNOB_HEIGHT * 0.5 - GROOVE_WIDTH * 0.5)
slot = s3d.box("slot", GROOVE_WIDTH, KNOB_OUTER_RADIUS * 2, KNOB_OUTER_RADIUS * 2)
slot = s3d.at(slot, x=GROOVE_WIDTH * 0.5, z=KNOB_HEIGHT * 0.5 - GROOVE_WIDTH * 0.5)
s3d.cut(groove_tool, slot)
s3d.cut(body, groove_tool)
s3d.hole(body, PIN_HOLE_RADIUS * 2, on=(PIN_HOLE_OFFSET, 0))
s3d.fillet(body, FILLET_RADIUS, edges="bottom")