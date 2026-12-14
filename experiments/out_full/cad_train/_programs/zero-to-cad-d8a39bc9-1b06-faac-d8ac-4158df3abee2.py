import sand3d as s3d
import math

PLATE_WIDTH = 80
PLATE_DEPTH = 50
PLATE_THICKNESS = 8
CHAMFER_SIZE = 1
BOSS_DIAMETER = 20
BOSS_HEIGHT = 4
HOLE_DIAMETER = 5
HOLE_DEPTH = 4
HEX_PITCH = 12
HEX_ROWS = 4
HEX_COLS = 6
SLOT_WIDTH = 6
SLOT_LENGTH = 70
TAB_WIDTH = 20
TAB_HEIGHT = 10

pitch_y = HEX_PITCH * math.sqrt(3) / 2
base = s3d.box("base", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICKNESS), x=-(PLATE_WIDTH / 2 - TAB_WIDTH / 2))
s3d.join(base, tab)
boss_side = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT - CHAMFER_SIZE), z=PLATE_THICKNESS)
boss_bevel = s3d.at(s3d.cone("boss bevel", BOSS_DIAMETER, CHAMFER_SIZE, d2=BOSS_DIAMETER - 2 * CHAMFER_SIZE), z=PLATE_THICKNESS + BOSS_HEIGHT - CHAMFER_SIZE)
s3d.join(base, boss_side, boss_bevel)
hole_rows = s3d.grid(HEX_COLS, HEX_ROWS, HEX_PITCH, pitch_y)
hole_rows = hole_rows.move(y=0)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=hole_rows.move(z=PLATE_THICKNESS + BOSS_HEIGHT - HOLE_DEPTH))
slot = s3d.at(s3d.extrude("slot cutter", s3d.slot(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + BOSS_HEIGHT), z=-(BOSS_HEIGHT / 2))
s3d.cut(base, slot)