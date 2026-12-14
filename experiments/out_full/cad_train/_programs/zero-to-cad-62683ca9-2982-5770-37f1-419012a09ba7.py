import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 10.0
PROFILE_TOP_WIDTH = 6.0
PROFILE_REAR_WIDTH = JAW_THICKNESS
BOSS_RADIUS = 4.0
BOSS_HEIGHT = 8.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET_FROM_REAR = 10.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 12.0
SLOT_OFFSET_FROM_REAR = 12.0
SLOT_DEPTH = JAW_THICKNESS / 2
RIB_WIDTH = 3.0
RIB_PROFILE_HEIGHT = 12.0
RIB_DEPTH = 5.0

jaw = s3d.box("jaw", JAW_LENGTH, PROFILE_REAR_WIDTH - PROFILE_TOP_WIDTH / 2, JAW_HEIGHT)
jaw = s3d.at(jaw, x=-BOSS_HEIGHT / 2)
boss = s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT)
boss = s3d.at(boss, x=0, y=0, z=JAW_HEIGHT / 2, ry=90, on=s3d.Frame((JAW_LENGTH / 2 - BOSS_HEIGHT / 2, 0, 0)))
s3d.join(jaw, boss)
s3d.hole(jaw, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-JAW_LENGTH / 2 + MOUNT_HOLE_OFFSET_FROM_REAR - BOSS_HEIGHT / 2, 0, JAW_HEIGHT)), s3d.Frame((-JAW_LENGTH / 2 + MOUNT_HOLE_OFFSET_FROM_REAR + MOUNT_HOLE_SPACING - BOSS_HEIGHT / 2, 0, JAW_HEIGHT))])
slot_x = -JAW_LENGTH / 2 + SLOT_OFFSET_FROM_REAR + SLOT_WIDTH / 2 - BOSS_HEIGHT / 2
positive_slot = s3d.box("positive side slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT)
positive_slot = s3d.at(positive_slot, x=slot_x, y=PROFILE_TOP_WIDTH / 2 - SLOT_DEPTH / 2 + PROFILE_REAR_WIDTH / 2 - PROFILE_TOP_WIDTH / 4, z=JAW_HEIGHT / 2)
negative_slot = s3d.box("negative side slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT)
negative_slot = s3d.at(negative_slot, x=slot_x, y=-PROFILE_REAR_WIDTH / 2 + SLOT_DEPTH / 2 + PROFILE_REAR_WIDTH / 2 - PROFILE_TOP_WIDTH / 4, z=JAW_HEIGHT / 2)
s3d.cut(jaw, positive_slot, negative_slot)
ribs = s3d.box("rear recess", RIB_DEPTH, RIB_WIDTH, RIB_PROFILE_HEIGHT)
ribs = s3d.at(ribs, x=-JAW_LENGTH / 2 - BOSS_HEIGHT / 2 + RIB_DEPTH / 2, z=JAW_HEIGHT / 2, on=s3d.grid(1, 3, 0, JAW_THICKNESS / 3))
s3d.cut(jaw, ribs)
