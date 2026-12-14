import sand3d as s3d

BRACKET_LEN = 80
BRACKET_WID = 40
BRACKET_THK = 8
SLOT_W = 12
SLOT_H = 30
HOLE_DIA = 6
HOLE_OFF = 15
RIB_W = 6
RIB_H = 12
RIB_SPACING = 20
RIB_THICK = 3
CHAMFER_D = 2
POCKET_CLEAR_W = 6
POCKET_LEN = BRACKET_LEN - 20
POCKET_OFFSET_Y = BRACKET_WID / 2 - POCKET_CLEAR_W / 2 - 5

bracket = s3d.box("Bracket", BRACKET_LEN, BRACKET_WID, BRACKET_THK)
s3d.pocket(bracket, s3d.rect(SLOT_W, SLOT_H), depth=BRACKET_THK + 2, on=bracket.face("top").move(x=-BRACKET_LEN / 2 + SLOT_W / 2))
s3d.hole(bracket, HOLE_DIA, on=s3d.grid(2, 2, BRACKET_LEN - 2 * HOLE_OFF, BRACKET_WID / 2).move(y=0))
s3d.pocket(bracket, s3d.rect(POCKET_LEN, POCKET_CLEAR_W), depth=BRACKET_THK + 2, on=bracket.face("top").move(y=POCKET_OFFSET_Y))
s3d.chamfer(bracket, CHAMFER_D, edges="side")
ribs = s3d.at(s3d.box("Rib", RIB_THICK, RIB_H, BRACKET_THK), x=BRACKET_LEN / 2 + RIB_THICK / 2, y=0, z=-BRACKET_THK / 2, on=s3d.grid(1, int(BRACKET_WID / RIB_SPACING), 0, RIB_SPACING))
s3d.join(bracket, ribs)