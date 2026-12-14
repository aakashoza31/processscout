import sand3d as s3d

HOUSING_WIDTH = 70.0
HOUSING_HEIGHT = 30.0
HOUSING_LENGTH = 20.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 4.0
CHAMFER_DISTANCE = 2.0
BORE_DIAMETER = 12.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0

outer_width = HOUSING_WIDTH + 2 * RIB_THICKNESS
outer_height = HOUSING_HEIGHT + 2 * RIB_THICKNESS
inner_width = HOUSING_WIDTH - 2 * WALL_THICKNESS
inner_height = HOUSING_HEIGHT - 2 * WALL_THICKNESS
housing = s3d.extrude("Housing", s3d.rect(outer_width, outer_height, chamfer=CHAMFER_DISTANCE), HOUSING_LENGTH)
s3d.pocket(housing, s3d.rect(inner_width, inner_height), depth=HOUSING_LENGTH)
side_hole_frames = s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING, on=s3d.Frame((0, 0, HOUSING_LENGTH / 2)).turn(ry=90))
s3d.hole(housing, MOUNT_HOLE_DIAMETER, depth=outer_width, on=side_hole_frames)