import sand3d as s3d

KNOB_DIAMETER = 60
KNOB_HEIGHT = 20
TAB_WIDTH = 15
TAB_HEIGHT = 5
CENTRAL_HOLE_DIAMETER = 8
FILLET_RADIUS = 1
CHAMFER_DISTANCE = 0.5
POCKET_DEPTH = 5
POCKET_WIDTH = 30
POCKET_HEIGHT = 10
SLOT_WIDTH = 8
SLOT_DEPTH = 2

body = s3d.cylinder("knob", KNOB_DIAMETER, KNOB_HEIGHT)
tab_center_x = KNOB_DIAMETER / 2 - TAB_WIDTH / 2
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, KNOB_HEIGHT), x=tab_center_x)
body = s3d.join(body, tab)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.fillet(body, FILLET_RADIUS, edges="top")
pocket = s3d.at(s3d.box("pocket tool", POCKET_WIDTH, POCKET_DEPTH + 2, POCKET_HEIGHT), x=tab_center_x, y=-TAB_HEIGHT / 2 + (POCKET_DEPTH + 2) / 2, z=KNOB_HEIGHT / 2 - POCKET_HEIGHT / 2)
body = s3d.cut(body, pocket)