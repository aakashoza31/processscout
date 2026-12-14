import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
PLATE_THICKNESS = 8.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIA = 6.0
MOUNT_OFFSET = 25.0
RIB_WIDTH = 6.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 3.0
CENTRAL_BOSS_DIA = 20.0
CENTRAL_BOSS_HEIGHT = 4.0

base = s3d.cylinder("Base", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(base, INNER_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIA, on=[(MOUNT_OFFSET, 0), (-MOUNT_OFFSET, 0), (0, MOUNT_OFFSET), (0, -MOUNT_OFFSET)])
s3d.chamfer(base, CHAMFER_SIZE, edges="top", angle=30)
rib_offset_y = INNER_DIAMETER / 2 + RIB_WIDTH / 2
boss_offset_y = INNER_DIAMETER / 2 + CENTRAL_BOSS_DIA / 2
rib = s3d.at(s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), y=rib_offset_y, z=0.01)
boss = s3d.at(s3d.cylinder("Boss", CENTRAL_BOSS_DIA, CENTRAL_BOSS_HEIGHT), y=boss_offset_y)
s3d.join(base, rib, boss)