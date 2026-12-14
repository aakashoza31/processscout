import sand3d as s3d

ARM_LENGTH = 100.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 15.0
CENTRAL_HOLE_DIAMETER = 12.0
CUTOUT_WIDTH = 8.0
CUTOUT_LENGTH = 20.0
CUTOUT_SPACING = 30.0
CUTOUT_COUNT = 3
CUTOUT_DEPTH = ARM_THICKNESS * 0.6
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_OFFSET_X = ARM_LENGTH * 0.25
MOUNT_OFFSET_Z = ARM_THICKNESS * 0.4
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="all", angle=30)
s3d.hole(arm, CENTRAL_HOLE_DIAMETER, on=s3d.Frame((0, 0, ARM_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))
rib_frames = s3d.grid(1, 2, py=ARM_WIDTH * 0.8).move(z=ARM_THICKNESS - RIB_HEIGHT / 2)
rib_tool = s3d.box("rib recess", ARM_LENGTH, RIB_WIDTH, RIB_HEIGHT + CHAMFER_DISTANCE * 2)
rib_tool = s3d.at(rib_tool, on=rib_frames)
s3d.cut(arm, rib_tool)
s3d.pocket(arm, s3d.rect(CUTOUT_WIDTH, CUTOUT_LENGTH), depth=CUTOUT_DEPTH, on=[s3d.Frame((-ARM_LENGTH / 2 + CUTOUT_SPACING, 0, ARM_THICKNESS))])
s3d.hole(arm, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-MOUNT_OFFSET_X, 0, MOUNT_OFFSET_Z + ARM_THICKNESS / 2), normal=(0, 1, 0), up=(1, 0, 0))])
