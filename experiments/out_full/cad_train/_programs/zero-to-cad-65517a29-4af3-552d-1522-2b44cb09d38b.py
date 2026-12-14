import sand3d as s3d
import math

ARM_SPAN = 80.0
ARM_ROOT_RADIUS = 8.0
ARM_TIP_RADIUS = 5.0
CURVE_START_Z = 20.0
ARC_CONTROL_X = 12.0
ARC_CONTROL_Z = 40.0
BOSS_HEIGHT = 12.0
BOSS_BASE_RADIUS = 7.0
BOSS_TOP_RADIUS = 4.0
SET_SCREW_DIAMETER = 3.0
SET_SCREW_DEPTH = 9.0
CHAMFER_SIZE = 0.8
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_SPACING = 30.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 10.0

boss_start_z = ARM_SPAN - BOSS_HEIGHT
screw_bottom_z = ARM_SPAN - SET_SCREW_DEPTH
center_x = -44.17
center_z = 40.83
arc_radius = math.hypot(ARM_ROOT_RADIUS-center_x, CURVE_START_Z-center_z)
start_angle = math.degrees(math.atan2(CURVE_START_Z-center_z, ARM_ROOT_RADIUS-center_x))
end_angle = math.degrees(math.atan2(boss_start_z-center_z, ARM_TIP_RADIUS-center_x))
chamfer_lower_z = ARM_SPAN - CHAMFER_SIZE
chamfer_lower_radius = BOSS_TOP_RADIUS + (BOSS_BASE_RADIUS-BOSS_TOP_RADIUS)*CHAMFER_SIZE/BOSS_HEIGHT
profile = s3d.poly([(0,10), (ARM_ROOT_RADIUS,10), (ARM_ROOT_RADIUS,CURVE_START_Z+10), s3d.arc(center=(center_x,center_z+10),r=arc_radius,start=start_angle,end=end_angle), (BOSS_BASE_RADIUS,boss_start_z+10), (chamfer_lower_radius,chamfer_lower_z+10), (BOSS_TOP_RADIUS-CHAMFER_SIZE,ARM_SPAN+10), (SET_SCREW_DIAMETER/2,ARM_SPAN+10), (SET_SCREW_DIAMETER/2,screw_bottom_z+10), (0,screw_bottom_z+10)])
arm = s3d.revolve("LinkageArm", profile)
rib = s3d.box("ReinforcingRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
s3d.join(arm, rib)