import sand3d as s3d
PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 5.0
PROTRUDE_WIDTH = 20.0
PROTRUDE_HEIGHT = 10.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
BOSS_CHAMFER = 1.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 12.0
RIB_THICKNESS = 2.0
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.at(plate, y=-2.5)
protrusion = s3d.at(s3d.box("Protrusion", PROTRUDE_WIDTH, PROTRUDE_HEIGHT, PLATE_THICKNESS), y=27.5, z=PLATE_THICKNESS)
s3d.join(plate, protrusion)
boss_lower = s3d.at(s3d.cone("Boss lower bevel", BOSS_DIAMETER - 2 * BOSS_CHAMFER, BOSS_CHAMFER, d2=BOSS_DIAMETER), y=-2.5, z=PLATE_THICKNESS)
boss_middle = s3d.at(s3d.cylinder("Boss middle", BOSS_DIAMETER, BOSS_HEIGHT - 2 * BOSS_CHAMFER), y=-2.5, z=PLATE_THICKNESS + BOSS_CHAMFER)
boss_upper = s3d.at(s3d.cone("Boss upper bevel", BOSS_DIAMETER, BOSS_CHAMFER, d2=BOSS_DIAMETER - 2 * BOSS_CHAMFER), y=-2.5, z=PLATE_THICKNESS + BOSS_HEIGHT - BOSS_CHAMFER)
s3d.join(boss_lower, boss_middle, boss_upper)
s3d.join(plate, boss_lower)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=25.0, y=12.5, z=PLATE_THICKNESS)
s3d.join(plate, rib)