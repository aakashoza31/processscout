import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
RIB_HEIGHT = 30.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 6.0
FILLET_RADIUS = 2.0
PILOT_HOLE_DIAMETER = 3.0
PILOT_HOLE_OFFSET_FROM_END = 20.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 82.0
MOUNT_HOLE_SPACING = 30.0
MOUNT_HOLE_OFFSET_FROM_END = 15.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0

rib_y = ARM_WIDTH / 2 - RIB_THICKNESS / 2
base = s3d.at(s3d.box("Part", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS), y=-1.5)
rib = s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS), y=rib_y - 1.5, z=ARM_THICKNESS)
s3d.join(base, rib)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.hole(base, PILOT_HOLE_DIAMETER, on=s3d.Frame((-ARM_LENGTH / 2 + PILOT_HOLE_OFFSET_FROM_END, -1.5, 0)))
mount_x = -ARM_LENGTH / 2 + MOUNT_HOLE_OFFSET_FROM_END
mount_y = rib_y + RIB_WIDTH / 2 - 1.5
mount_z = ARM_THICKNESS + RIB_THICKNESS / 2
mount_frames = [s3d.Frame((mount_x, mount_y, mount_z), normal=(0, 1, 0)), s3d.Frame((mount_x + MOUNT_HOLE_SPACING, mount_y, mount_z), normal=(0, 1, 0))]
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=ARM_WIDTH + RIB_WIDTH + ARM_THICKNESS, csk=(MOUNT_HOLE_COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=mount_frames)
slot_x = ARM_LENGTH / 2 - SLOT_LENGTH / 2 - 5.0
s3d.pocket(base, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=ARM_THICKNESS, on=s3d.Frame((slot_x, -1.5, ARM_THICKNESS)))