import sand3d as s3d

WIDTH = 60.0
DEPTH = 30.0
SPACER_THICKNESS = 8.0
BOSS_WIDTH = 20.0
BOSS_DEPTH = 12.0
BOSS_HEIGHT = 12.0
MOUNT_PLATE_THICKNESS = 3.0
MOUNT_PLATE_HEIGHT = 15.0
MOUNT_PLATE_DEPTH = 10.0
TOP_CHAMFER = 1.0
BOSS_FILLET = 0.3
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 15.0

base = s3d.box("Part", WIDTH, DEPTH, SPACER_THICKNESS)
boss = s3d.extrude("Boss", s3d.rect(BOSS_WIDTH, BOSS_DEPTH, r=BOSS_FILLET), BOSS_HEIGHT)
boss = s3d.chamfer(boss, TOP_CHAMFER, edges="top")
boss = s3d.at(boss, z=SPACER_THICKNESS)
s3d.join(base, boss)
s3d.hole(base, HOLE_DIAMETER, depth=SPACER_THICKNESS + BOSS_HEIGHT, on=s3d.grid(2, 1, HOLE_OFFSET))
plate_y = -0.5 * DEPTH + 0.5 * MOUNT_PLATE_DEPTH
plate = s3d.at(s3d.box("MountPlate", WIDTH, MOUNT_PLATE_THICKNESS, MOUNT_PLATE_HEIGHT), y=plate_y, z=SPACER_THICKNESS)
s3d.join(base, plate)