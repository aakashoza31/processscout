import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 30.0
THICKNESS = 12.0
CHAMFER_SIZE = 1.0
RIDGE_HEIGHT = 2.5
RIDGE_WIDTH = 4.0
RIDGE_OFFSET = 5.0
RIB_HEIGHT = 10.0
RIB_WIDTH = 2.0
RIB_THICKNESS = 1.5
RIB_COUNT = 6
MOUNT_HOLE_DIAMETER = 3.0
MOUNT_HOLE_RADIUS = OUTER_DIAMETER / 2 - 10.0
MOUNT_HOLE_COUNT = 4

outer_radius = OUTER_DIAMETER / 2
ridge_outer_radius = outer_radius - RIDGE_OFFSET
ridge_inner_radius = ridge_outer_radius - RIDGE_WIDTH

plate = s3d.cylinder("Disk", OUTER_DIAMETER, THICKNESS)
s3d.hole(plate, INNER_DIAMETER, depth=THICKNESS - CHAMFER_SIZE, on=plate.face("top"))
s3d.hole(plate, MOUNT_HOLE_DIAMETER, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_RADIUS))
ridge = s3d.tube("Raised annular ridge", ridge_outer_radius * 2, ridge_inner_radius * 2, RIDGE_HEIGHT)
s3d.join(plate, s3d.at(ridge, z=THICKNESS))
rib = s3d.box("Radial rib", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS)
s3d.join(plate, s3d.at(rib, on=s3d.ring(RIB_COUNT, outer_radius)))
