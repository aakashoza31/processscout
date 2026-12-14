import sand3d as s3d
import math
ARM_LENGTH = 80.0
ARM_HEIGHT = 25.0
ARM_THICKNESS = 12.0
KEYWAY_WIDTH = 4.0
KEYWAY_DEPTH = 40.0
KEYWAY_CENTER_X = 0.0
COUNTERSINK_CENTER_Z = 12.5
SET_SCREW_DIAMETER = 4.0
SET_SCREW_COUNTERSINK_DIA = 8.0
COUNTERSINK_ANGLE = 82.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET_Y = 0.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 15.0
RIB_THICKNESS = 4.0
CHAMFER_DISTANCE = 0.5
base = s3d.box("Arm", ARM_LENGTH, ARM_THICKNESS, ARM_HEIGHT)
s3d.pocket(base, s3d.rect(KEYWAY_DEPTH, ARM_THICKNESS), depth=KEYWAY_WIDTH, on=s3d.Frame(origin=(KEYWAY_CENTER_X, 0, ARM_HEIGHT)))
s3d.hole(base, SET_SCREW_DIAMETER, on=s3d.Frame(origin=(0, 0, ARM_HEIGHT / 2), normal=(1, 0, 0)))
countersink_depth = (SET_SCREW_COUNTERSINK_DIA / 2 - SET_SCREW_DIAMETER / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
sink = s3d.at(s3d.cone("Countersink", SET_SCREW_DIAMETER, countersink_depth, d2=SET_SCREW_COUNTERSINK_DIA), x=ARM_LENGTH / 2 - countersink_depth, y=0, z=ARM_HEIGHT / 2, ry=90)
s3d.cut(base, sink)
rib_z = ARM_HEIGHT / 2 - RIB_THICKNESS / 2 - 0.2
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), x=-ARM_LENGTH / 4, z=rib_z + ARM_HEIGHT / 2)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=30)