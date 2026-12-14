import sand3d as s3d

HOUSING_LENGTH = 80.0
HOUSING_WIDTH = 50.0
HOUSING_THICKNESS = 10.0
GROOVE_WIDTH = 15.0
GROOVE_DEPTH = 6.0
THROUGH_HOLE_DIAMETER = 12.0
THROUGH_HOLE_OFFSET_X = 20.0
BEVEL_DISTANCE = 2.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNTER_SINK_DEPTH = 2.0
MOUNT_HOLE_CSK_ANGLE = 82.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 5.0

housing = s3d.extrude("housing", s3d.poly([
    (-HOUSING_LENGTH / 2, -HOUSING_WIDTH / 2),
    (HOUSING_LENGTH / 2, -HOUSING_WIDTH / 2),
    (HOUSING_LENGTH / 2, HOUSING_WIDTH / 2 - BEVEL_DISTANCE),
    (HOUSING_LENGTH / 2 - BEVEL_DISTANCE, HOUSING_WIDTH / 2),
    (-HOUSING_LENGTH / 2, HOUSING_WIDTH / 2),
]), HOUSING_THICKNESS)

# Recess the middle of the right end, with its cutter running across the end face.
groove = s3d.box("groove cutter", GROOVE_DEPTH * 2, GROOVE_WIDTH, HOUSING_WIDTH - 2 * GROOVE_DEPTH)
groove = s3d.at(groove, x=HOUSING_LENGTH / 2 - GROOVE_DEPTH / 2, y=0, z=HOUSING_THICKNESS / 2)
s3d.cut(housing, groove)

# The main bore is offset left of centre in the centred housing.
s3d.hole(housing, THROUGH_HOLE_DIAMETER, on=[s3d.Frame((THROUGH_HOLE_OFFSET_X - HOUSING_LENGTH / 2, 0, 0))])

# Four corner fixings are drilled through and countersunk from the top face.
mounts = s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=mounts, csk=(MOUNT_HOLE_COUNTER_SINK_DEPTH, MOUNT_HOLE_CSK_ANGLE))