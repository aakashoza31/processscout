import sand3d as s3d

BRACKET_LENGTH = 70
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 8
SLOT_LENGTH = 20
SLOT_WIDTH = 8
RIB_LENGTH = 30
RIB_WIDTH = 20
BOSS_THICKNESS = 6
THROUGH_HOLE_DIA = 10
CHAMFER_DIST = 1.5

bracket = s3d.box("Bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
# The rectangular slot is centred; the round hole shares its centre.
s3d.cut(bracket, s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, BRACKET_THICKNESS + BOSS_THICKNESS + 2 * CHAMFER_DIST), z=0))
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, BOSS_THICKNESS), z=BRACKET_THICKNESS)
s3d.join(bracket, rib)
s3d.hole(bracket, THROUGH_HOLE_DIA)
s3d.chamfer(bracket, CHAMFER_DIST)