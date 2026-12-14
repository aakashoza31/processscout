import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 10.0
SLOT_WIDTH = 8.0
SLOT_LENGTH = 30.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 5.0

base_profile = s3d.poly([
    (-BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2),
    (BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2),
    (BLOCK_LENGTH / 2, -BLOCK_WIDTH / 2 + NOTCH_DEPTH),
    (BLOCK_LENGTH / 2 - NOTCH_WIDTH, -BLOCK_WIDTH / 2 + NOTCH_DEPTH),
    (BLOCK_LENGTH / 2 - NOTCH_WIDTH, BLOCK_WIDTH / 2),
    (-BLOCK_LENGTH / 2, BLOCK_WIDTH / 2),
])
part = s3d.extrude("Part", base_profile, BLOCK_HEIGHT)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(part, boss)
s3d.fillet(part, FILLET_RADIUS, edges="bottom")
s3d.chamfer(part, CHAMFER_DISTANCE, edges="top")
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, BLOCK_WIDTH - 2 * MOUNT_HOLE_OFFSET).turn(rx=90).move(z=BLOCK_HEIGHT / 2))
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, BLOCK_HEIGHT + BOSS_HEIGHT), z=0)
s3d.cut(part, slot)