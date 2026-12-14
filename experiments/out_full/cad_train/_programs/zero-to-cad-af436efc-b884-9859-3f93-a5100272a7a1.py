import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 8.0
MOUNT_HOLE_OFFSET = 10.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 4.0
CHAMFER_DIST = 0.5

base = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
rib_length = PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET
left_x = -PLATE_LENGTH / 2 + RIB_THICKNESS / 2
right_x = left_x + PLATE_LENGTH - RIB_THICKNESS
rib = s3d.box("Rib", RIB_THICKNESS, rib_length, RIB_HEIGHT)
left_rib = s3d.at(s3d.copy(rib), x=left_x, z=PLATE_THICKNESS)
right_rib = s3d.at(s3d.copy(rib), x=right_x, z=PLATE_THICKNESS)
s3d.delete(rib)
s3d.join(base, boss)
s3d.join(base, left_rib)
s3d.join(base, right_rib)
s3d.chamfer(base, CHAMFER_DIST, edges="side")