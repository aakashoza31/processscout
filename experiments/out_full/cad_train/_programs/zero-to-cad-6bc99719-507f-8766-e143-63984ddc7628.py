import sand3d as s3d

TOTAL_HEIGHT = 60.0
BASE_HEIGHT = 30.0
SHOULDER_HEIGHT = 10.0
BODY_DIA = 30.0
SHOULDER_DIA = 45.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 5.0
TAP_DIA = 5.0
HOLE_OFFSET_X = 10.0
BOSS_WIDTH = 12.0
BOSS_LENGTH = 20.0
BOSS_HEIGHT = 3.0

body = s3d.cylinder("body", BODY_DIA, TOTAL_HEIGHT)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIA, SHOULDER_HEIGHT), z=BASE_HEIGHT)
s3d.join(body, shoulder)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH + SLOT_DEPTH / 100.0, SLOT_WIDTH, TOTAL_HEIGHT), x=BODY_DIA / 2.0 - SLOT_DEPTH / 2.0 + (SLOT_DEPTH + SLOT_DEPTH / 100.0) / 2.0)
s3d.cut(body, slot)
s3d.hole(body, TAP_DIA, on=(HOLE_OFFSET_X, 0))
boss = s3d.box("boss", BOSS_WIDTH, BOSS_LENGTH, BOSS_HEIGHT)
s3d.join(body, boss)