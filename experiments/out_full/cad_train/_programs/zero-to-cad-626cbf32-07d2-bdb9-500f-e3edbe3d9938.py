import sand3d as s3d
BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 30.0
BRACKET_THICKNESS = 8.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = BRACKET_THICKNESS * 0.5
POCKET_WIDTH = 20.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = 3.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
RIB_OFFSET = 10.0
CHAMFER_SIZE = 0.5
base = s3d.extrude("Bracket", s3d.rect(BRACKET_WIDTH, BRACKET_LENGTH), BRACKET_THICKNESS)
s3d.pocket(base, s3d.rect(SLOT_WIDTH, BRACKET_LENGTH), depth=SLOT_DEPTH, on=base.face("top"))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=base.face("top"))
ribs = s3d.at(s3d.extrude("Ribs", s3d.rect(RIB_THICKNESS, BRACKET_LENGTH), RIB_HEIGHT), x=-RIB_OFFSET, z=BRACKET_THICKNESS)
rib_right = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, BRACKET_LENGTH), RIB_HEIGHT), x=RIB_OFFSET, z=BRACKET_THICKNESS)
s3d.join(base, ribs, rib_right)
s3d.chamfer(base, CHAMFER_SIZE, edges="side")