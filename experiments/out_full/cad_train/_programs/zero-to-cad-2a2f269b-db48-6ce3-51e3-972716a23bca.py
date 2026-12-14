import sand3d as s3d

HOUSING_LENGTH = 80
HOUSING_WIDTH = 40
HOUSING_HEIGHT = 20
WALL_THICKNESS = 2
GROOVE_WIDTH = 6
GROOVE_DEPTH = 2
REAR_CHAMFER = 1
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 30
MOUNT_HOLE_OFFSET = 5
RIB_THICKNESS = 1.5
RIB_HEIGHT = 5

housing = s3d.box("Housing", HOUSING_WIDTH, HOUSING_LENGTH, HOUSING_HEIGHT)
# Hollow from the open top, leaving a 2 mm floor and walls.
s3d.pocket(housing, s3d.rect(HOUSING_WIDTH - 2 * WALL_THICKNESS, HOUSING_LENGTH - 2 * WALL_THICKNESS), depth=HOUSING_HEIGHT - WALL_THICKNESS)
# The shallow transverse channel is cut into the top rim.
s3d.pocket(housing, s3d.rect(GROOVE_WIDTH, HOUSING_LENGTH - 2 * WALL_THICKNESS), depth=GROOVE_DEPTH)
# Mounting holes through the floor, two across the width and two along the length.
s3d.hole(housing, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, HOUSING_WIDTH - 2 * WALL_THICKNESS - 2 * MOUNT_HOLE_OFFSET, MOUNT_HOLE_SPACING))
# Internal cross ribs are fused to the floor.
ribs = s3d.at(s3d.box("Ribs", RIB_THICKNESS, RIB_HEIGHT, RIB_THICKNESS), z=WALL_THICKNESS + RIB_HEIGHT / 2 - RIB_THICKNESS / 2, on=s3d.grid(1, 2, 0, HOUSING_LENGTH - 2 * WALL_THICKNESS - RIB_THICKNESS))
s3d.join(housing, ribs)
s3d.chamfer(housing, REAR_CHAMFER, edges="side", angle=45)