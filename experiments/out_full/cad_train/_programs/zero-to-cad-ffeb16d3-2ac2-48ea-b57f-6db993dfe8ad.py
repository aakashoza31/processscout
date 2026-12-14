import sand3d as s3d
import math

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 6.0
RIDGE_WIDTH = 20.0
RIDGE_HEIGHT = 10.0
RIDGE_CHAMFER_ANGLE = 30.0
RIDGE_CHAMFER_DIST = RIDGE_HEIGHT * math.tan(math.radians(RIDGE_CHAMFER_ANGLE))
HOLE_DIAMETER = 6.0
COUNTERSINK_DIAMETER = 10.0
COUNTERSINK_ANGLE = 82.0
HOLE_SPACING = 60.0
HOLE_OFFSET = HOLE_SPACING / 2.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
RIB_MARGIN = 10.0
CORNER_OFFSET = 10.0
MOUNT_HOLE_DIA = 4.0
EDGE_CHAMFER = 0.5

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
ridge_wall_height = RIDGE_HEIGHT - RIDGE_CHAMFER_DIST
ridge_wall = s3d.extrude("ridge_wall", s3d.rect(PLATE_LENGTH, RIDGE_WIDTH), ridge_wall_height)
ridge_wall = s3d.at(ridge_wall, z=PLATE_THICKNESS)
ridge_bevel = s3d.extrude("ridge_bevel", s3d.rect(PLATE_LENGTH, RIDGE_WIDTH), RIDGE_CHAMFER_DIST, taper=45.0)
ridge_bevel = s3d.at(ridge_bevel, z=PLATE_THICKNESS + ridge_wall_height)
s3d.join(plate, ridge_wall, ridge_bevel)
rib_length = PLATE_LENGTH - 2.0 * RIB_MARGIN
rib = s3d.box("rib", rib_length, RIB_WIDTH, RIB_HEIGHT)
rib_cross = s3d.box("rib_cross", RIB_WIDTH, rib_length, RIB_HEIGHT)
s3d.join(plate, rib, rib_cross)
s3d.hole(plate, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), depth=RIDGE_HEIGHT - 0.5, on=s3d.grid(1, 2, 0, HOLE_SPACING))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * CORNER_OFFSET, PLATE_WIDTH - 2 * CORNER_OFFSET))
s3d.chamfer(plate, EDGE_CHAMFER, angle=10.0)