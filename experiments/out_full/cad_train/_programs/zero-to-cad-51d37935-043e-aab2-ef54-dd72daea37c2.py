import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 5.0
CORNER_CHAMFER = 4.0
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 8.0
BOSS_CHAMFER = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
MOUNT_HOLE_DIAMETER = 8.0
MOUNT_HOLE_OFFSET = 20.0

base = s3d.extrude("BasePlate", s3d.rect(PLATE_SIZE, PLATE_SIZE, chamfer=CORNER_CHAMFER), PLATE_THICKNESS)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_SIZE - 2 * MOUNT_HOLE_OFFSET, PLATE_SIZE - 2 * MOUNT_HOLE_OFFSET))
outer_rib = s3d.extrude("PeripheralRib", s3d.rect(PLATE_SIZE, PLATE_SIZE), RIB_HEIGHT)
inner_rib = s3d.extrude("RibOpening", s3d.rect(PLATE_SIZE - 2 * RIB_WIDTH, PLATE_SIZE - 2 * RIB_WIDTH), RIB_HEIGHT)
rib = s3d.cut(outer_rib, inner_rib)
rib = s3d.at(rib, z=PLATE_THICKNESS)
boss = s3d.extrude("CentralBoss", s3d.circle(BOSS_DIAMETER), BOSS_HEIGHT, taper=BOSS_CHAMFER / BOSS_HEIGHT)
boss = s3d.at(boss, z=PLATE_THICKNESS)
s3d.join(base, rib, boss)