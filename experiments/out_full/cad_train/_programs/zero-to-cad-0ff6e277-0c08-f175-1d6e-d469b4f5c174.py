import sand3d as s3d

OVERALL_DIAMETER = 80.0
COVER_THICKNESS = 10.0
RIM_FILLET = 2.0
SLIT_WIDTH = 4.0
SLIT_HEIGHT = COVER_THICKNESS + 2.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0
THREAD_DIAMETER = 8.0
CHAMFER_DISTANCE = 0.5
NUM_SLITS = 8
TWIST_ANGLE = 360.0

cover = s3d.cylinder("Cover", OVERALL_DIAMETER, COVER_THICKNESS)
s3d.fillet(cover, RIM_FILLET, edges="top bottom")
slit = s3d.extrude("slit", s3d.rect(SLIT_WIDTH, SLIT_HEIGHT), SLIT_HEIGHT)
slits = s3d.at(slit, on=s3d.ring(NUM_SLITS, OVERALL_DIAMETER / 2 - RIM_FILLET - SLIT_WIDTH / 2))
s3d.cut(cover, slits)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.transform(boss, z=-BOSS_HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="bottom")
s3d.join(cover, boss)
s3d.hole(cover, THREAD_DIAMETER, depth=COVER_THICKNESS + BOSS_HEIGHT)