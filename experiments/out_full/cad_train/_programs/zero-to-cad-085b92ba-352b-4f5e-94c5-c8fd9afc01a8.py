import sand3d as s3d

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 15.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
THREAD_DIA = 5.0
THREAD_DEPTH = BOSS_HEIGHT - 1.0
RIM_FILLET_RADIUS = 1.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 6.0
POCKET_DEPTH = 4.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_COUNT = 4

base = s3d.cylinder("knob", OUTER_RADIUS * 2, KNOB_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=KNOB_HEIGHT)
s3d.join(base, boss)
s3d.hole(base, THREAD_DIA, depth=THREAD_DEPTH, on=s3d.Frame((0, 0, KNOB_HEIGHT + BOSS_HEIGHT)))
pocket = s3d.at(s3d.box("pocket", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=OUTER_RADIUS - POCKET_DEPTH / 2, z=(KNOB_HEIGHT - POCKET_HEIGHT) / 2)
s3d.cut(base, pocket)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), z=(KNOB_HEIGHT - RIB_HEIGHT) / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_THICKNESS))
s3d.join(base, ribs)