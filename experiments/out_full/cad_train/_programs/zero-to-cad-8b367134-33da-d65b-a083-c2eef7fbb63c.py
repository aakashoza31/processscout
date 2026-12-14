import sand3d as s3d

OUTER_WIDTH = 60
OUTER_HEIGHT = 40
HOUSING_LENGTH = 80
WALL_THICKNESS = 5
BORE_DIAMETER = 20
TAB_WIDTH = 20
TAB_HEIGHT = 12
SLOT_WIDTH = 8
SLOT_LENGTH = OUTER_HEIGHT - 2 * WALL_THICKNESS
SLOT_SPACING = 12
SLOT_COUNT = 4
SLOT_DEPTH = WALL_THICKNESS / 2
MOUNT_HOLE_DIAMETER = 5
MOUNT_HOLE_OFFSET = 15

housing = s3d.at(s3d.box("Housing", OUTER_WIDTH, OUTER_HEIGHT, HOUSING_LENGTH), x=-10)
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, HOUSING_LENGTH), x=29.99)
s3d.join(housing, tab)
slots = s3d.box("side slot", SLOT_DEPTH + 2, SLOT_WIDTH, SLOT_LENGTH)
for side in (-1, 1):
    frames = s3d.grid(1, SLOT_COUNT, 0, SLOT_SPACING).move(x=side * OUTER_WIDTH / 2 - 10, z=HOUSING_LENGTH - SLOT_LENGTH / 2)
    s3d.cut(housing, s3d.at(s3d.copy(slots), on=frames))
s3d.hole(housing, BORE_DIAMETER, on=s3d.Frame((-10, 0, 0)), depth=HOUSING_LENGTH)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, OUTER_WIDTH - 2 * MOUNT_HOLE_OFFSET, OUTER_HEIGHT - 2 * MOUNT_HOLE_OFFSET).move(x=-10), depth=HOUSING_LENGTH)