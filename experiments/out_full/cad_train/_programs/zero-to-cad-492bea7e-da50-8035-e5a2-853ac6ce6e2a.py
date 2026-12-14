import sand3d as s3d

OUTER_SIZE = 60
HOUSING_HEIGHT = 30
WALL_THICKNESS = 5
RIB_WIDTH = 10
RIB_HEIGHT = 20
PIN_DIAMETER = 5
MOUNT_HOLE_DIAMETER = 4
CHAMFER_SIZE = 1

housing = s3d.box("Housing", OUTER_SIZE, OUTER_SIZE, HOUSING_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", OUTER_SIZE - 2 * WALL_THICKNESS, OUTER_SIZE - 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
rib_length = OUTER_SIZE - 4 * WALL_THICKNESS
rib = s3d.at(s3d.box("Internal rib", RIB_WIDTH, rib_length, RIB_HEIGHT), y=-OUTER_SIZE / 2 + WALL_THICKNESS + rib_length / 2, z=WALL_THICKNESS)
s3d.join(housing, rib)
s3d.hole(housing, PIN_DIAMETER, on=s3d.Frame((0, 0, HOUSING_HEIGHT / 2), normal=(1, 0, 0)))
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, OUTER_SIZE - 2 * (WALL_THICKNESS + 5), OUTER_SIZE - 2 * (WALL_THICKNESS + 5)))
s3d.chamfer(housing, CHAMFER_SIZE, angle=1)