import sand3d as s3d

OUTER_RADIUS = 20.0
KNOB_HEIGHT = 25.0
SHAFT_RADIUS = 6.0
SHAFT_HEIGHT = 12.0
SENSOR_CUT_WIDTH = 8.0
SENSOR_CUT_HEIGHT = 12.0
SENSOR_CUT_DEPTH = 5.0
CHAMFER_LEN = 0.5

knob = s3d.cylinder("knob", OUTER_RADIUS * 2, KNOB_HEIGHT)
shaft = s3d.cylinder("shaft", SHAFT_RADIUS * 2, SHAFT_HEIGHT)
s3d.join(knob, shaft)
cutter_depth = SENSOR_CUT_DEPTH + OUTER_RADIUS
cutter = s3d.at(s3d.box("sensor pocket tool", SENSOR_CUT_WIDTH, SENSOR_CUT_HEIGHT, cutter_depth), x=OUTER_RADIUS, z=KNOB_HEIGHT - SENSOR_CUT_DEPTH)
s3d.cut(knob, cutter)
s3d.chamfer(knob, CHAMFER_LEN, edges="top")