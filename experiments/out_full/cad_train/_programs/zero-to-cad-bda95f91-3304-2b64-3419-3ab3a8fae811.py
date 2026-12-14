import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_HEIGHT = 20.0
WALL_THICKNESS = 4.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
RIB_SPACING = 8.0
RIB_ROWS = 3
GROUND_HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_SIZE = 1.0
BOSS_DIAMETER = 12.0
BOSS_HEIGHT = 6.0

rib_length = BASE_LENGTH - 2 * WALL_THICKNESS
base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=CHAMFER_SIZE), BASE_HEIGHT)
ribs = s3d.at(s3d.box("rib", rib_length, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(1, RIB_ROWS, 0, RIB_SPACING).move(y=-RIB_SPACING))
s3d.join(base, s3d.transform(ribs, z=-RIB_HEIGHT))
s3d.hole(base, GROUND_HOLE_DIAMETER)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, boss)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
