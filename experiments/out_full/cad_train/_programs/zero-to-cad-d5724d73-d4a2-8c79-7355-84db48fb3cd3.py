import sand3d as s3d

SHEET_WIDTH = 80.0
SHEET_LENGTH = 100.0
SHEET_THICKNESS = 5.0
OUTER_CHAMFER = 0.5
SLOT_WIDTH = 5.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 2.5
SLOT_FILLET = 0.8
SLOT_ROWS = 3
SLOT_COLUMNS = 4
SLOT_SPACING_X = 15.0
SLOT_SPACING_Y = 25.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 2.0
RIB_THICKNESS = 1.0
RIB_WIDTH = 10.0
RIB_SPACING = 20.0

rib_overlap = RIB_THICKNESS / 10
base = s3d.at(s3d.box("base", SHEET_WIDTH, SHEET_LENGTH, SHEET_THICKNESS), z=RIB_THICKNESS - rib_overlap)
s3d.chamfer(base, OUTER_CHAMFER, edges="all")
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=RIB_THICKNESS - rib_overlap + SHEET_THICKNESS)
s3d.fillet(boss, SLOT_FILLET, edges="all")
s3d.join(base, boss)
slots = s3d.grid(SLOT_COLUMNS, SLOT_ROWS, SLOT_SPACING_X, SLOT_SPACING_Y)
cutter = s3d.at(s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=SLOT_FILLET), SLOT_DEPTH + SLOT_DEPTH / 10), z=RIB_THICKNESS - rib_overlap + SHEET_THICKNESS + BOSS_HEIGHT - SLOT_DEPTH)
s3d.cut(base, s3d.at(cutter, on=slots))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS + rib_overlap), on=s3d.grid(1, 6, 0, RIB_SPACING), y=0, z=0)
s3d.join(base, ribs)