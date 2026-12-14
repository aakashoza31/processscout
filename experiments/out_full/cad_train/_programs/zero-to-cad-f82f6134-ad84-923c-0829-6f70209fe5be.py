import sand3d as s3d

BACK_WIDTH = 80.0
BACK_HEIGHT = 50.0
FRONT_WIDTH = 90.0
FRONT_THICKNESS = 6.0
WEB_HEIGHT = 30.0
THICKNESS = 5.0
CHAMFER = 1.0
HOLE_DIAMETER = 5.0
HOLE_CSK_DIAMETER = 9.0
HOLE_CSK_ANGLE = 90
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 20.0
HOLE_COUNT_X = 2
HOLE_COUNT_Y = 2

slot_width = 20.0
slot_height = WEB_HEIGHT * 0.6
cutter_depth = THICKNESS + 2.0

profile = s3d.poly([
    (-BACK_WIDTH / 2, 0.0),
    (-FRONT_WIDTH / 2, 0.0),
    (-FRONT_WIDTH / 2, FRONT_THICKNESS),
    (-BACK_WIDTH / 2, FRONT_THICKNESS + WEB_HEIGHT),
    (BACK_WIDTH / 2, FRONT_THICKNESS + WEB_HEIGHT),
    (FRONT_WIDTH / 2, FRONT_THICKNESS),
    (FRONT_WIDTH / 2, 0.0),
    (BACK_WIDTH / 2, 0.0),
])
bracket = s3d.extrude("PanelBracket", profile, THICKNESS)
slot = s3d.at(s3d.extrude("slot", s3d.rect(slot_width, slot_height), cutter_depth), y=FRONT_THICKNESS + WEB_HEIGHT / 2)
s3d.cut(bracket, slot)
s3d.chamfer(bracket, CHAMFER, edges="all")