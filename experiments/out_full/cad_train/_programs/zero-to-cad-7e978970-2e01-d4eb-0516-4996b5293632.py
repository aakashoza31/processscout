import sand3d as s3d

CLAMP_LENGTH = 80.0
CLAMP_HEIGHT = 30.0
CLAMP_THICKNESS = 10.0
SLOT_WIDTH = 6.0
SLOT_SPACING = 20.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 8.0
FRONT_CHAMFER = 2.0

base = s3d.box("ClampBase", CLAMP_LENGTH, CLAMP_HEIGHT, CLAMP_THICKNESS)
s3d.chamfer(base, FRONT_CHAMFER, edges="side", angle=45)
boss = s3d.at(s3d.cylinder("CentralBoss", BOSS_DIAMETER, BOSS_HEIGHT), z=CLAMP_THICKNESS)
s3d.join(base, boss)