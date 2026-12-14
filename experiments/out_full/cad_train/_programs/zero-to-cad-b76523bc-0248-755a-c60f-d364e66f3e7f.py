import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 3.0
RIB_CLEARANCE = 1.0
SWEEP_RADIUS = 30.0
CHAMFER_DIST = 1.0
PIN_HOLE_DIA = 5.0
MOUNT_HOLE_DIA = 6.0
HOLE_SPACING = 25.0
rib_offset_y = ARM_WIDTH / 2 - RIB_WIDTH / 2 - RIB_CLEARANCE
path = s3d.spline([(0, 0, 0), (ARM_LENGTH * 0.25, 0, 0), (ARM_LENGTH * 0.5, 0, SWEEP_RADIUS / 2), (ARM_LENGTH * 0.75, 0, SWEEP_RADIUS), (ARM_LENGTH, 0, 2 * SWEEP_RADIUS)])
arm = s3d.sweep("Arm", s3d.rect(ARM_THICKNESS, ARM_WIDTH), path)
rib = s3d.sweep("Rib", s3d.rect(RIB_THICKNESS, RIB_WIDTH), path)
rib = s3d.at(rib, y=rib_offset_y)
arm = s3d.join(arm, rib)
s3d.hole(arm, PIN_HOLE_DIA, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)))
mounts = [s3d.Frame((x, side * (ARM_WIDTH + RIB_WIDTH), 0), normal=(0, 1, 0)) for x in (-HOLE_SPACING / 2, HOLE_SPACING / 2) for side in (-1, 1)]
s3d.hole(arm, MOUNT_HOLE_DIA, on=mounts)