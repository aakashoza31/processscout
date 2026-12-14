import sand3d as s3d

OVERALL_WIDTH = 80
OVERALL_HEIGHT = 60
THICKNESS = 4
BEARING_DIAMETER = 30
BOSS_WIDTH = 30
BOSS_HEIGHT = 30
BOSS_THICKNESS = 8
TAB_WIDTH = 40
TAB_LENGTH = 25
SLOT_WIDTH = 10
SLOT_LENGTH = 20
CHAMFER_SIZE = 1.5
RIB_WIDTH = 5
RIB_SPACING = 15
RIB_HEIGHT = OVERALL_HEIGHT - 20

base = s3d.extrude("Parametric part", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT, chamfer=CHAMFER_SIZE), THICKNESS)
s3d.hole(base, BEARING_DIAMETER)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_LENGTH, THICKNESS), y=OVERALL_HEIGHT / 2 + TAB_LENGTH / 2)
s3d.join(base, tab)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, THICKNESS + THICKNESS), y=OVERALL_HEIGHT / 2 + TAB_LENGTH / 2)
s3d.cut(base, slot)
boss = s3d.at(s3d.box("boss", BOSS_WIDTH, BOSS_HEIGHT, BOSS_THICKNESS), z=THICKNESS)
s3d.join(base, boss)
ribs = s3d.at(s3d.box("rib cutter", RIB_WIDTH, RIB_HEIGHT, THICKNESS + THICKNESS), z=THICKNESS + BOSS_THICKNESS - (THICKNESS + THICKNESS) / 2)
s3d.cut(base, s3d.at(ribs, x=-30), s3d.at(s3d.copy(ribs), x=-15), s3d.at(s3d.copy(ribs), x=0), s3d.at(s3d.copy(ribs), x=15))
