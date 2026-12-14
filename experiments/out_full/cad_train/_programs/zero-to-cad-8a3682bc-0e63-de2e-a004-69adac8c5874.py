import sand3d as s3d
HORIZONTAL_LENGTH = 80.0
VERTICAL_LENGTH = 70.0
THICKNESS = 8.0
LEG_WIDTH = 30.0
POCKET_LENGTH = 20.0
POCKET_WIDTH = 6.0
FILLET_RADIUS = 3.0
POCKET_CENTER_X = HORIZONTAL_LENGTH / 2 - POCKET_LENGTH / 2 - 5.0
POCKET_CENTER_Y = THICKNESS / 2
horizontal = s3d.extrude("horizontal leg", s3d.rect(HORIZONTAL_LENGTH, THICKNESS), LEG_WIDTH, both=True)
vertical = s3d.at(s3d.extrude("vertical leg", s3d.rect(THICKNESS, VERTICAL_LENGTH), LEG_WIDTH, both=True), x=HORIZONTAL_LENGTH / 2 - THICKNESS / 2)
bracket = s3d.join(horizontal, vertical)
pocket = s3d.at(s3d.extrude("pocket cutter", s3d.rect(POCKET_LENGTH, POCKET_WIDTH), LEG_WIDTH + 0.01, both=True), x=POCKET_CENTER_X, y=POCKET_CENTER_Y)
bracket = s3d.cut(bracket, pocket)
bracket = s3d.fillet(bracket, FILLET_RADIUS, edges="side")