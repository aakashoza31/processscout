import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_INNER_RADIUS = 8.0
KNOB_HEIGHT = 25.0
GROOVE_DEPTH = 5.0
GROOVE_WIDTH = 8.0
GROOVE_Z = 12.0
PIN_HOLE_RADIUS = 2.0
PIN_HOLE_DEPTH = 6.0
PIN_HOLE_Z = 10.0
CHAMFER_DIST = 0.8

knob = s3d.cylinder("Knob", 2 * KNOB_OUTER_RADIUS, KNOB_HEIGHT)
s3d.hole(knob, 2 * KNOB_INNER_RADIUS)
groove_tool = s3d.at(s3d.cylinder("finger groove tool", GROOVE_DEPTH, GROOVE_DEPTH), x=KNOB_OUTER_RADIUS, z=GROOVE_Z - GROOVE_DEPTH)
pin_tool = s3d.at(s3d.cylinder("retaining pin tool", 2 * PIN_HOLE_RADIUS, PIN_HOLE_DEPTH), x=KNOB_INNER_RADIUS / 2, z=PIN_HOLE_Z - PIN_HOLE_DEPTH)
s3d.cut(knob, groove_tool, pin_tool)
s3d.chamfer(knob, CHAMFER_DIST, edges="top", angle=30)