import sand3d as s3d
OUTER_DIA = 80.0
BASE_THICK = 8.0
EMBOSS_DIA = 30.0
EMBOSS_HEIGHT = 2.0
SLIT_WIDTH = 4.0
NUM_SLITS = 12
FILLET_RADIUS = 0.5
RIB_THICK = 1.0
RIB_MARGIN = 5.0
HOLE_DIA = 4.0
HOLE_OFFSET_RADIUS = OUTER_DIA / 2.0 - 6.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 2.0
BOSS_ANGLE_DEG = 45.0
RADIUS_CENTER = (EMBOSS_DIA + OUTER_DIA) / 4.0
SLOT_LEN = OUTER_DIA / 2.0 - EMBOSS_DIA / 2.0
TOTAL_THICK = BASE_THICK + EMBOSS_HEIGHT
RIB_RADIUS = OUTER_DIA / 2.0 - RIB_MARGIN
BOSS_OFFSET_RADIUS = OUTER_DIA / 2.0 - 10.0
CUTTER_HEIGHT = BASE_THICK + EMBOSS_HEIGHT + RIB_THICK + BOSS_HEIGHT
base = s3d.cylinder("base", OUTER_DIA, BASE_THICK)
emboss = s3d.at(s3d.cylinder("emboss", EMBOSS_DIA, EMBOSS_HEIGHT), z=BASE_THICK)
s3d.join(base, emboss)
rib = s3d.at(s3d.cylinder("rib", RIB_RADIUS * 2, RIB_THICK), z=TOTAL_THICK)
s3d.join(base, rib)
slits = s3d.at(s3d.extrude("slit cutter", s3d.rect(SLIT_WIDTH, SLOT_LEN), CUTTER_HEIGHT, both=True), on=s3d.ring(NUM_SLITS, RADIUS_CENTER), z=BASE_THICK / 2)
s3d.cut(base, slits)
s3d.hole(base, HOLE_DIA, on=s3d.ring(4, HOLE_OFFSET_RADIUS))
boss = s3d.at(s3d.cylinder("underside boss", BOSS_DIA, BOSS_HEIGHT), x=24.75, y=24.75, z=-BOSS_HEIGHT)
s3d.join(base, boss)