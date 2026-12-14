import sand3d as s3d

SLEEVE_OUTER_DIA = 60.0
SLEEVE_LENGTH = 30.0
WALL_THICKNESS = 3.0
BOSS_DIA = 30.0
BOSS_LENGTH = 15.0
KEYWAY_WIDTH = 10.0
FILLET_RADIUS = 1.0

sleeve = s3d.cylinder("Sleeve", SLEEVE_OUTER_DIA, SLEEVE_LENGTH)
cavity = s3d.at(s3d.cylinder("Cavity", SLEEVE_OUTER_DIA - 2 * WALL_THICKNESS, SLEEVE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(sleeve, cavity)
boss = s3d.fillet(s3d.cylinder("Boss", BOSS_DIA, BOSS_LENGTH), FILLET_RADIUS, edges=["top", "bottom"])
s3d.join(sleeve, boss)
keyway = s3d.box("Keyway", WALL_THICKNESS + 0.5, WALL_THICKNESS + 1.0, KEYWAY_WIDTH)
keyway = s3d.at(keyway, x=SLEEVE_OUTER_DIA / 2 - (WALL_THICKNESS + 0.5) / 2, z=SLEEVE_LENGTH / 2 - KEYWAY_WIDTH / 2)
s3d.cut(sleeve, keyway)