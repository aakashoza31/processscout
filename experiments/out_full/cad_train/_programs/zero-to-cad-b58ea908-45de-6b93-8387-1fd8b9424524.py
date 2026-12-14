import sand3d as s3d

JAW_LENGTH = 80.0
JAW_HEIGHT = 30.0
JAW_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 70.0
RIB_WIDTH = 6.0
RIB_LENGTH = 60.0
RIB_HEIGHT = 15.0
MOUNT_CHAMFER = 1.5
EDGE_FILLET = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 40.0

jaw = s3d.box("Jaw", JAW_LENGTH, JAW_THICKNESS, JAW_HEIGHT)
s3d.pocket(jaw, s3d.rect(RIB_LENGTH - 8, RIB_HEIGHT - 8), depth=RIB_WIDTH / 2 + JAW_THICKNESS / 2, on=s3d.Frame((0, -JAW_THICKNESS / 2, JAW_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.pocket(jaw, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=JAW_THICKNESS, on=s3d.Frame((0, JAW_THICKNESS / 2, JAW_HEIGHT / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.chamfer(jaw, MOUNT_CHAMFER, edges="side")