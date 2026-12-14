import sand3d as s3d

OUTER_DIAMETER = 80.0
HOUSING_LENGTH = 40.0
WALL_THICKNESS = 2.0
BORE_DIAMETER = 20.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
BASE_FILLET_RADIUS = 5.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 15.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 20.0
RIB_CHAMFER = 0.5

housing = s3d.cylinder("Housing", OUTER_DIAMETER, HOUSING_LENGTH)
housing = s3d.cut(housing, s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HOUSING_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS))
housing = s3d.fillet(housing, BASE_FILLET_RADIUS, edges="bottom")
housing = s3d.chamfer(housing, EDGE_CHAMFER, edges="top")
s3d.hole(housing, BORE_DIAMETER)
s3d.hole(housing, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * MOUNT_HOLE_OFFSET, 2 * MOUNT_HOLE_OFFSET))
rib = s3d.at(s3d.box("Internal rib", WALL_THICKNESS, RIB_WIDTH, RIB_HEIGHT), x=WALL_THICKNESS / 2, y=-OUTER_DIAMETER / 2 + WALL_THICKNESS / 2, z=(HOUSING_LENGTH - RIB_HEIGHT) / 2)
s3d.join(housing, rib)