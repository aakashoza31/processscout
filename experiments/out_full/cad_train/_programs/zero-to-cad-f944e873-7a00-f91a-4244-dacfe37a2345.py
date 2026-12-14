import sand3d as s3d

HOUSING_OUTER_RADIUS = 45.0
HOUSING_LENGTH = 80.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 2.0
FILLET_RADIUS = 2.0
RESONATOR_RADIUS = HOUSING_OUTER_RADIUS - WALL_THICKNESS - 5.0
RESONATOR_LENGTH = 40.0
RESONATOR_OFFSET_Z = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_RADIUS = 30.0

housing = s3d.cylinder("Housing", 2 * HOUSING_OUTER_RADIUS, HOUSING_LENGTH)
center_bore = s3d.cylinder("center bore", 2 * WALL_THICKNESS, HOUSING_LENGTH)
s3d.cut(housing, center_bore)
resonator = s3d.at(s3d.cylinder("resonator cavity", 2 * RESONATOR_RADIUS, RESONATOR_LENGTH), z=RESONATOR_OFFSET_Z)
s3d.cut(housing, resonator)
mount_holes = s3d.at(s3d.cylinder("mount holes", MOUNT_HOLE_DIAMETER, HOUSING_LENGTH + 2 * FILLET_RADIUS), on=s3d.grid(2, 1, MOUNT_HOLE_RADIUS), z=-FILLET_RADIUS)
s3d.cut(housing, mount_holes)
s3d.fillet(housing, FILLET_RADIUS, edges="all")