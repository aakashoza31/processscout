import sand3d as s3d
BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 50.0
BLOCK_HEIGHT = 20.0
SPHERE_RADIUS = 12.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 15.0
SLOT_FILLET_RADIUS = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_MARGIN = 8.0
EDGE_CHAMFER = 1.0
block = s3d.at(s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT), z=BLOCK_HEIGHT / 2)
s3d.chamfer(block, EDGE_CHAMFER, edges="all")
sphere = s3d.sphere("Spherical pocket tool", SPHERE_RADIUS * 2)
sphere = s3d.at(sphere, z=BLOCK_HEIGHT - SPHERE_RADIUS)
s3d.cut(block, sphere)
slot_tool = s3d.extrude("Slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET_RADIUS), BLOCK_HEIGHT + EDGE_CHAMFER * 2)
slot_tool = s3d.at(slot_tool, z=BLOCK_HEIGHT / 2 - EDGE_CHAMFER)
s3d.cut(block, slot_tool)
hole_x = BLOCK_LENGTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIAMETER / 2
hole_y = BLOCK_WIDTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIAMETER / 2
s3d.hole(block, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))