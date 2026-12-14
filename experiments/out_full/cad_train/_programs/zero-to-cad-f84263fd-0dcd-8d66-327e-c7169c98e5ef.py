import sand3d as s3d
import math

PIVOT_RADIUS = 12
ARM_THICKNESS = 10
ARM_LENGTH = 80
PIVOT_HOLE_DIA = 6
POCKET_WIDTH = 12
POCKET_DEPTH = 8
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
MOUNT_HOLE_DIA = 4
MOUNT_SPACING = 30

ARC_CENTER_Z = ARM_LENGTH - 0.5
ARC_RADIUS = math.sqrt((ARM_THICKNESS / 2) ** 2 + 5 ** 2)
ARC_START_ANGLE = math.degrees(math.atan2(0.5, ARM_THICKNESS / 2))
ARC_AXIS_ANGLE = math.degrees(math.acos(-ARM_THICKNESS / (2 * ARC_RADIUS)))
crown = s3d.poly([(PIVOT_RADIUS, 0), (PIVOT_RADIUS + ARM_THICKNESS, 0), (PIVOT_RADIUS + ARM_THICKNESS, ARM_LENGTH), s3d.arc(center=(ARM_THICKNESS / 2, ARC_CENTER_Z), r=ARC_RADIUS, start=ARC_START_ANGLE, end=ARC_AXIS_ANGLE), (PIVOT_RADIUS, 0)])
arm = s3d.revolve("Arm", crown)
pocket = s3d.box("pocket tool", POCKET_DEPTH, ARM_LENGTH, POCKET_WIDTH)
pocket = s3d.at(pocket, x=PIVOT_RADIUS + ARM_THICKNESS - POCKET_DEPTH / 2, y=0, z=-POCKET_WIDTH / 2)
s3d.cut(arm, pocket)
mount_tool = s3d.cylinder("mount tool", MOUNT_HOLE_DIA, ARM_THICKNESS * 2)
mount_tool = s3d.at(mount_tool, x=PIVOT_RADIUS + ARM_THICKNESS / 2, y=0, z=-ARM_THICKNESS)
s3d.cut(arm, s3d.at(s3d.copy(mount_tool), y=MOUNT_SPACING / 2), s3d.at(mount_tool, y=-MOUNT_SPACING / 2))
s3d.soften(arm, FILLET_RADIUS, angle=30)
