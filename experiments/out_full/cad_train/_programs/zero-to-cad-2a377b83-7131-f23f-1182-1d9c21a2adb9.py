import sand3d as s3d
ARM_LENGTH = 30
ARM_WIDTH = 20
BLOCK_THICKNESS = 10
CAVITY_RADIUS = 6
RIB_THICKNESS = 2
RIB_LENGTH = 22
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5

horizontal = s3d.box("horizontal bar", ARM_WIDTH + 2 * ARM_LENGTH, ARM_WIDTH, BLOCK_THICKNESS)
vertical = s3d.box("vertical bar", ARM_WIDTH, ARM_WIDTH + 2 * ARM_LENGTH, BLOCK_THICKNESS)
s3d.join(horizontal, vertical)
s3d.hole(horizontal, 2 * CAVITY_RADIUS)
s3d.fillet(horizontal, FILLET_RADIUS, edges="top")