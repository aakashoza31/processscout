import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 50.0
BRACKET_THICKNESS = 8.0
OPENING_LENGTH = 40.0
OPENING_WIDTH = 30.0
INSERT_CENTER_SPACING = 30.0
INSERT_CLEARANCE = 6.5
CBORE_DIAMETER = 8.0
CBORE_DEPTH = 2.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
CHAMFER_DISTANCE = 1.0

plate = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="all")
s3d.pocket(plate, s3d.rect(OPENING_LENGTH, OPENING_WIDTH), depth=BRACKET_THICKNESS / 2, on=plate.face("top"))
ribs = s3d.at(s3d.box("Side ribs", RIB_HEIGHT, BRACKET_WIDTH, RIB_THICKNESS), x=BRACKET_LENGTH / 2 + RIB_HEIGHT / 2, z=BRACKET_THICKNESS / 2)
rib_image = s3d.transform(s3d.copy(ribs), mirror="x")
s3d.join(plate, ribs, rib_image)