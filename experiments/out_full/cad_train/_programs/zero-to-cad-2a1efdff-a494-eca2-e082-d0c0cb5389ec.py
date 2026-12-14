import sand3d as s3d

WIDTH = 80.0
HEIGHT = 30.0
THICK = 6.0
INNER_OFFSET = THICK
SLOT_W = 20.0
SLOT_H = 12.0
FILLET_R = 2.0
CHAMFER_SZ = 1.0
HOLE_DIA = 5.0
HOLE_SPACING = 40.0
RIB_THK = 3.0
RIB_H = 12.0

INNER_WIDTH = WIDTH - 2 * INNER_OFFSET
INNER_HEIGHT = HEIGHT - 2 * INNER_OFFSET
CUTTER_DEPTH = THICK + 0.01
RIB_X = WIDTH / 2 - INNER_OFFSET - RIB_THK / 2

base = s3d.extrude("base", s3d.rect(WIDTH, HEIGHT), THICK)
s3d.cut(base, s3d.extrude("inner cavity", s3d.rect(INNER_WIDTH, INNER_HEIGHT), CUTTER_DEPTH))
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_THK, RIB_H), THICK), on=s3d.grid(2, 1, 2 * RIB_X))
s3d.join(base, ribs)
s3d.fillet(base, FILLET_R, edges="top")
s3d.chamfer(base, CHAMFER_SZ, edges="bottom")