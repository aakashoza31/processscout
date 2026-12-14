import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 15.0
VENT_WIDTH = 5.0
VENT_HEIGHT = 3.0
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 10.0
VENT_ROWS = 4
VENT_COLS = 2
VENT_DEPTH = 6.0
RIB_FILLET = 0.2

arm = s3d.box("arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(ARM_LENGTH, RIB_WIDTH, r=RIB_FILLET), RIB_HEIGHT), z=ARM_THICKNESS)
s3d.join(arm, rib)
vent = s3d.extrude("vent_tool", s3d.rect(VENT_WIDTH, VENT_HEIGHT), VENT_DEPTH)
side = s3d.Frame((0, ARM_WIDTH / 2, ARM_THICKNESS / 2), normal=(0, -1, 0), up=(0, 0, 1))
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y, on=side)
s3d.cut(arm, s3d.at(vent, on=vent_frames))
s3d.hole(arm, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, ARM_LENGTH - 2 * MOUNT_HOLE_OFFSET), depth=ARM_THICKNESS + RIB_HEIGHT + 2)
