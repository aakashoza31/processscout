import sand3d as s3d

OUTER_RADIUS = 40.0
HEIGHT = 60.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 20.0
MOUNT_HOLE_DIAM = 5.0
MOUNT_HOLE_COUNT = 3
MOUNT_HOLE_RADIUS = OUTER_RADIUS - 5.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
CHAMFER_SIZE = 5.0

base = s3d.cylinder("Main body", 2 * OUTER_RADIUS, HEIGHT)
boss_lower = s3d.at(s3d.cylinder("Boss lower", 2 * BOSS_RADIUS, BOSS_HEIGHT - CHAMFER_SIZE), z=HEIGHT)
boss_chamfer = s3d.at(s3d.cone("Boss chamfer", 2 * BOSS_RADIUS, CHAMFER_SIZE, d2=2 * (BOSS_RADIUS - CHAMFER_SIZE)), z=HEIGHT + BOSS_HEIGHT - CHAMFER_SIZE)
s3d.join(base, boss_lower, boss_chamfer)
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_DEPTH + CHAMFER_SIZE, SLOT_WIDTH), HEIGHT + 2 * CHAMFER_SIZE, both=True)
slot = s3d.at(slot, x=OUTER_RADIUS - SLOT_DEPTH / 2 + CHAMFER_SIZE / 2)
s3d.cut(base, slot)
s3d.hole(base, MOUNT_HOLE_DIAM, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS).move(z=HEIGHT))