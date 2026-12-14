import sand3d as s3d

PLATE_LEN = 80.0
PLATE_WID = 60.0
PLATE_THK = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
BOSS_DIA = 20.0
BOSS_H = 10.0
BOSS_FILLET = 2.0
HOLE_DIA = 6.0
HOLE_DEPTH = 4.0
HOLE_COLS = 3
HOLE_ROWS = 2
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 30.0
CHAMFER_DIST = 1.0

outer = s3d.extrude("lower plate", s3d.rect(PLATE_LEN + 2 * RIB_WIDTH, PLATE_WID + 2 * RIB_WIDTH, chamfer=CHAMFER_DIST), RIB_HEIGHT)
raised = s3d.at(s3d.extrude("raised plate", s3d.rect(PLATE_LEN, PLATE_WID, chamfer=CHAMFER_DIST), PLATE_THK - RIB_HEIGHT), z=RIB_HEIGHT)
boss = s3d.fillet(s3d.cylinder("boss", BOSS_DIA, BOSS_H), BOSS_FILLET)
s3d.join(outer, raised, boss)