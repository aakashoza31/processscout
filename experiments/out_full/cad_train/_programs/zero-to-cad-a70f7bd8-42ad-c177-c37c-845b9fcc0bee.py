import sand3d as s3d

HEX_FLAT_WIDTH = 80.0
CAP_HEIGHT = 20.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 8.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_RADIUS = 30.0
MOUNT_HOLE_COUNT = 6

cap = s3d.extrude("hex_cap", s3d.polygon(6, HEX_FLAT_WIDTH), CAP_HEIGHT)
s3d.chamfer(cap, CHAMFER_SIZE, angle=30)
boss = s3d.at(s3d.cylinder("central_boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=CAP_HEIGHT - BOSS_HEIGHT)
s3d.join(cap, boss)
s3d.hole(cap, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))