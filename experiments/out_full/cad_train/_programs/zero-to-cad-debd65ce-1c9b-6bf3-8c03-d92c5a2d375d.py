import sand3d as s3d

OUTER_DIA = 60.0
INNER_DIA = 30.0
COLLAR_HEIGHT = 15.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 12.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 5.0
REINFORCEMENT_THICKNESS = 2.0
REINFORCEMENT_FACTOR = 0.6
SLOT_COUNT = 4
SLOT_START_ANGLE = 0.0
SLOT_ARRAY_ANGLE = 360.0

reinforcement_radius = INNER_DIA / 2 + REINFORCEMENT_FACTOR * (OUTER_DIA - INNER_DIA) / 2
slot_center_radius = (INNER_DIA + OUTER_DIA) / 4
collar = s3d.at(s3d.cylinder("collar", OUTER_DIA, COLLAR_HEIGHT), z=REINFORCEMENT_THICKNESS)
s3d.hole(collar, INNER_DIA)
s3d.hole(collar, MOUNT_HOLE_DIA, on=[(MOUNT_HOLE_OFFSET, 0), (-2 * MOUNT_HOLE_OFFSET, 0)])
reinforcement = s3d.cylinder("reinforcement", 2 * reinforcement_radius, REINFORCEMENT_THICKNESS)
s3d.join(collar, reinforcement)
slot = s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH)
slot = s3d.at(slot, z=COLLAR_HEIGHT - SLOT_DEPTH + REINFORCEMENT_THICKNESS)
s3d.cut(collar, s3d.at(slot, on=s3d.ring(SLOT_COUNT, slot_center_radius, start=SLOT_START_ANGLE, angle=SLOT_ARRAY_ANGLE)))