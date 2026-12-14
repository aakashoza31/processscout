import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
HOLE_DIAMETER = 8.0
CORNER_FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_OFFSET = 10.0
COUNTERSINK_ANGLE = 45.0
COUNTERSINK_DEPTH = 2.0

plate = s3d.box("plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.at(s3d.box("rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, rib)
cone_top_diameter = COUNTERSINK_ANGLE - 2 * PLATE_THICKNESS * math.tan(math.radians(COUNTERSINK_DEPTH / 2))
underside_cut = s3d.cone("underside countersink", COUNTERSINK_ANGLE, PLATE_THICKNESS, d2=cone_top_diameter)
s3d.cut(plate, underside_cut)
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, PLATE_LENGTH - 2 * MOUNT_OFFSET))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top", angle=30)
