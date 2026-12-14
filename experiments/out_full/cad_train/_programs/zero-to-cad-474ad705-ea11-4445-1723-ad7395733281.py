import sand3d as s3d

LEAF_WIDTH = 80.0
LEAF_HEIGHT = 60.0
LEAF_THICKNESS = 5.0
RIB_THICKNESS = 2.0
RIB_SPACING = 10.0
RIB_EXTRA_HEIGHT = 2.0
CENTRAL_HOLE_DIAMETER = 12.0
EDGE_CHAMFER = 0.5
MOUNT_HOLE_OFFSET = 20.0
MOUNT_HOLE_DIAMETER = 6.0

part = s3d.box("leaf", LEAF_WIDTH, LEAF_HEIGHT, LEAF_THICKNESS)
s3d.chamfer(part, EDGE_CHAMFER)
rib_height = LEAF_THICKNESS + RIB_EXTRA_HEIGHT
vertical = s3d.at(s3d.box("vertical rib", RIB_THICKNESS, LEAF_HEIGHT, rib_height), on=s3d.grid(8, 1, RIB_SPACING), z=0)
horizontal = s3d.at(s3d.box("horizontal rib", LEAF_WIDTH, RIB_THICKNESS, rib_height), on=s3d.grid(1, 6, 0, RIB_SPACING), z=0)
s3d.join(part, vertical, horizontal)
s3d.hole(part, MOUNT_HOLE_DIAMETER, on=[(-LEAF_WIDTH / 2 + MOUNT_HOLE_OFFSET, 0), (LEAF_WIDTH / 2 - MOUNT_HOLE_OFFSET, 0)])