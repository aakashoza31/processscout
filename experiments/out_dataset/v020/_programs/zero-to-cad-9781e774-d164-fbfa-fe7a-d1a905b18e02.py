import sand3d as s3d

BASE_WIDTH = 80.0
BASE_HEIGHT = 60.0
BASE_DEPTH = 12.0
RIB_THICKNESS = 6.0
RIB_HEIGHT = 15.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
HOLE_DIAMETER = 4.0
PATTERN_SPACING_X = 30.0
PATTERN_SPACING_Y = 20.0
CHAMFER_SIZE = 1.0

bracket = s3d.box("Bracket", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
rib = s3d.at(s3d.box("Rib", RIB_THICKNESS, BASE_HEIGHT, RIB_HEIGHT), x=BASE_WIDTH / 2 - RIB_THICKNESS / 2, z=BASE_DEPTH)
other_rib = s3d.transform(s3d.copy(rib), mirror="x")
s3d.join(bracket, rib, other_rib)
s3d.pocket(bracket, s3d.rect(SLOT_WIDTH, SLOT_LENGTH), depth=BASE_DEPTH, on=bracket.face("top"))
s3d.hole(bracket, HOLE_DIAMETER, on=s3d.grid(2, 2, PATTERN_SPACING_X, PATTERN_SPACING_Y))
s3d.chamfer(bracket, CHAMFER_SIZE)