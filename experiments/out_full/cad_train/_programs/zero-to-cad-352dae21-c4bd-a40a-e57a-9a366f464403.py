import sand3d as s3d

CONDUIT_LEN = 80.0
CONDUIT_W = 30.0
CONDUIT_H = 20.0
WALL = 4.0
RIB_H = 12.0
RIB_T = 6.0
OPENING_W = 12.0
OPENING_H = 15.0
CHAMFER = 1.5

OUTER_W = CONDUIT_W + 2 * WALL
OUTER_H = CONDUIT_H + 2 * WALL
OPENING_CENTER_Y = WALL / 2 + OPENING_W / 2

conduit = s3d.extrude("Conduit", s3d.rect(OUTER_W, OUTER_H), CONDUIT_LEN)
void = s3d.extrude("Inner void", s3d.rect(CONDUIT_W, CONDUIT_H), CONDUIT_LEN + 0.02, both=True)
s3d.cut(conduit, s3d.at(void, z=CONDUIT_LEN / 2))
opening = s3d.extrude("Opening cutter", s3d.rect(4.04, OPENING_W), OPENING_H, both=True)
opening = s3d.at(opening, x=OUTER_W / 2 - 2.005, y=OPENING_CENTER_Y, z=CONDUIT_LEN / 2, ry=90)
s3d.cut(conduit, opening)
rib = s3d.box("Rib", RIB_T, RIB_H, CONDUIT_LEN)
rib = s3d.at(rib, x=OUTER_W / 2 + RIB_T / 2, z=0)
s3d.join(conduit, rib)
s3d.chamfer(conduit, CHAMFER, edges="side")