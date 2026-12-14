import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
BOSS_RADIUS = 5.0
BOSS_EXTRA_HEIGHT = 2.0
HOLE_RADIUS = 2.5
SLOT_LENGTH = 20.0
SLOT_WIDTH = 6.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_END_OFFSET = 12.0
CHAMFER_DIM = 0.8
RIB_HEIGHT = 2.0
RIB_THICKNESS = 3.0
RIB_SPACING = 8.0

base = s3d.extrude("ParametricArm", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DIM), ARM_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, ARM_THICKNESS + BOSS_EXTRA_HEIGHT), z=0)
s3d.join(base, boss)
s3d.hole(base, 2 * HOLE_RADIUS)
slot_y = ARM_WIDTH / 2 - SLOT_WIDTH / 2 - 5
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS)
slots = s3d.at(slots, on=[s3d.Frame((-ARM_LENGTH / 2 + 10 + SLOT_LENGTH / 2, slot_y, 0)), s3d.Frame((-ARM_LENGTH / 2 + 10 + SLOT_LENGTH / 2, -slot_y, 0)), s3d.Frame((ARM_LENGTH / 2 - 10 - SLOT_LENGTH / 2, slot_y, 0)), s3d.Frame((ARM_LENGTH / 2 - 10 - SLOT_LENGTH / 2, -slot_y, 0))])
s3d.cut(base, slots)
mounts = [s3d.Frame((x, y, 0)) for x in (-ARM_LENGTH / 2 + MOUNT_END_OFFSET, ARM_LENGTH / 2 - MOUNT_END_OFFSET) for y in (-ARM_WIDTH / 4, 0, ARM_WIDTH / 4)]
s3d.hole(base, 2 * MOUNT_HOLE_RADIUS, on=mounts)
rib_width = ARM_WIDTH - 2 * MOUNT_HOLE_RADIUS - 4
rib_count = int((ARM_LENGTH - 2 * MOUNT_END_OFFSET) // (RIB_THICKNESS + RIB_SPACING))
available_len = ARM_LENGTH - 2 * MOUNT_END_OFFSET - rib_count * RIB_THICKNESS
spacing = available_len / (rib_count + 1)
ribs = s3d.extrude("Underside rib", s3d.rect(RIB_THICKNESS, rib_width), RIB_HEIGHT)
rib_positions = [-ARM_LENGTH / 2 + MOUNT_END_OFFSET + spacing + RIB_THICKNESS / 2 + i * (RIB_THICKNESS + spacing) for i in range(rib_count)]
ribs = s3d.at(ribs, on=[s3d.Frame((x, 0, -RIB_HEIGHT)) for x in rib_positions])
s3d.join(base, ribs)