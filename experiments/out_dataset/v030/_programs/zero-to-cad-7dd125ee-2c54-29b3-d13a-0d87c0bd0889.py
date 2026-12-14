import sand3d as s3d

KNOB_OUTER_RADIUS = 30.0
KNOB_HEIGHT = 40.0
SHAFT_RADIUS = 10.0
SHAFT_HEIGHT = 15.0
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_DEPTH = 5.0
SENSOR_POCKET_WIDTH = 15.0
SENSOR_POCKET_HEIGHT = 12.0
SENSOR_POCKET_DEPTH = 4.0
CHAMFER_SIZE = 1.0

body_height = KNOB_HEIGHT - SHAFT_HEIGHT
body = s3d.tube("Knob", KNOB_OUTER_RADIUS * 2, SHAFT_RADIUS * 2, body_height)
s3d.at(body, z=SHAFT_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")
tab = s3d.box("Index tab", TAB_WIDTH, TAB_HEIGHT, TAB_DEPTH)
s3d.at(tab, x=KNOB_OUTER_RADIUS + TAB_DEPTH / 2, z=KNOB_HEIGHT / 2 + TAB_DEPTH / 2)
s3d.join(body, tab)
pocket_profile = s3d.rect(SENSOR_POCKET_WIDTH, SENSOR_POCKET_HEIGHT)
pocket = s3d.extrude("Sensor pocket tool", pocket_profile, SENSOR_POCKET_DEPTH)
s3d.at(pocket, x=KNOB_OUTER_RADIUS - SENSOR_POCKET_DEPTH / 2, z=KNOB_HEIGHT * 0.75)
s3d.cut(body, pocket)