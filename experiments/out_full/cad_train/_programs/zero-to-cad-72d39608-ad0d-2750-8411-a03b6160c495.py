import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 8.0
BOSS_EMBED = -0.2
base = s3d.box("Base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
frame = s3d.extrude("RibOuter", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), RIB_HEIGHT)
s3d.pocket(frame, s3d.rect(PLATE_LENGTH - 2 * RIB_WIDTH, PLATE_WIDTH - 2 * RIB_WIDTH), depth=RIB_HEIGHT)
s3d.at(frame, z=PLATE_THICKNESS)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
s3d.at(boss, z=BOSS_EMBED)
s3d.join(base, frame, boss)