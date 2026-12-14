import sand3d as s3d

LEAF_LENGTH = 80.0
LEAF_WIDTH = 30.0
LEAF_THICKNESS = 5.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 2.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 10.0
EDGE_CHAMFER = 0.5
TAB_LENGTH = 8.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 2.0
BOSS_DIAMETER = 6.0
BOSS_HEIGHT = LEAF_THICKNESS + RIB_HEIGHT
HOLE_ROWS = 2
HOLE_COLS = 4

base = s3d.extrude("base", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), LEAF_THICKNESS)
rim = s3d.extrude("peripheral rib", s3d.rect(LEAF_LENGTH, LEAF_WIDTH), RIB_HEIGHT, on=s3d.Frame((0, 0, LEAF_THICKNESS)))
inner = s3d.extrude("rim opening", s3d.rect(LEAF_LENGTH - 2 * RIB_OFFSET, LEAF_WIDTH - 2 * RIB_OFFSET), RIB_HEIGHT, on=s3d.Frame((0, 0, LEAF_THICKNESS)))
rim = s3d.cut(rim, inner)
boss = s3d.cylinder("central boss", BOSS_DIAMETER, BOSS_HEIGHT)
tabs = s3d.at(s3d.extrude("underside tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), TAB_HEIGHT), on=s3d.grid(2, 2, LEAF_LENGTH - 2 * RIB_OFFSET - TAB_LENGTH, LEAF_WIDTH - 2 * RIB_OFFSET - TAB_WIDTH), z=-TAB_HEIGHT)
s3d.join(base, rim, boss, tabs)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.chamfer(base, EDGE_CHAMFER, angle=1)
