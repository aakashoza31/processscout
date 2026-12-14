import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 10.0
KEY_SLOT_WIDTH = 8.0
KEY_SLOT_LENGTH = 20.0
KEY_SLOT_DEPTH = 6.0
BASE_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 1.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_OFFSET = 8.0
POCKET_WIDTH = 12.0
POCKET_LENGTH = 30.0
POCKET_DEPTH = 4.0

rib_extrusion = ARM_THICKNESS - 2 * EDGE_CHAMFER
base = s3d.box("Arm", ARM_WIDTH, ARM_LENGTH, ARM_THICKNESS)
hole_frame = s3d.Frame((0, 0, 0), normal=(0, 1, 0))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=ARM_LENGTH, on=s3d.grid(2, 1, ARM_WIDTH - 2 * MOUNT_HOLE_OFFSET, on=hole_frame))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, rib_extrusion), z=ARM_THICKNESS)
s3d.join(base, rib)
pocket_tool = s3d.at(s3d.box("Side pocket tool", POCKET_DEPTH, POCKET_WIDTH, POCKET_LENGTH), x=ARM_WIDTH / 2 - POCKET_DEPTH / 2, y=ARM_LENGTH / 2, z=-POCKET_LENGTH / 2)
s3d.cut(base, pocket_tool)
s3d.chamfer(base, EDGE_CHAMFER, angle=45, edges="top")
s3d.fillet(base, BASE_FILLET_RADIUS, edges="bottom")