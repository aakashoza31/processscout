import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 2.5
KEYWAY_OFFSET = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DIST = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
RIB_START = 15.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
keyway_x = KEYWAY_OFFSET - ARM_LENGTH / 2
keyway = s3d.at(s3d.box("keyway cutter", KEYWAY_WIDTH, KEYWAY_DEPTH + ARM_THICKNESS, ARM_THICKNESS + ARM_THICKNESS), x=keyway_x, y=ARM_WIDTH / 2 - KEYWAY_DEPTH / 2 + ARM_THICKNESS / 2)
s3d.cut(arm, keyway)
s3d.hole(arm, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
s3d.fillet(arm, FILLET_RADIUS, edges="top")
ribs = [s3d.at(s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_THICKNESS), x=x, y=0, z=0) for x in (-25, -13, -1, 11, 23, 35)]
s3d.join(arm, ribs)
s3d.chamfer(arm, CHAMFER_DIST, edges="bottom")