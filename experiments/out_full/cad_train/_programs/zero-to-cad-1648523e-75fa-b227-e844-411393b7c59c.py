import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
WALL_THICKNESS = 2.0
PIN_HOLE_DIAMETER = 5.0
PIN_HOLE_DEPTH = ARM_THICKNESS - 2 * WALL_THICKNESS - 1.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
RIB_SPACING = 12.0
SLOT_WIDTH = 6.0
SLOT_DEPTH = WALL_THICKNESS + 1.0

arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(ARM_LENGTH - 2 * WALL_THICKNESS, ARM_WIDTH - 2 * WALL_THICKNESS, chamfer=CHAMFER_DISTANCE), ARM_THICKNESS + 2), z=-1)
s3d.cut(arm, cavity)
rib_count = int((ARM_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING) + 1
rib_start = -ARM_LENGTH / 2 + WALL_THICKNESS + RIB_SPACING / 2
rib_tool = s3d.box("RibPocket", RIB_WIDTH, WALL_THICKNESS, RIB_HEIGHT)
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING, on=s3d.Frame((rib_start + (rib_count - 1) * RIB_SPACING / 2, ARM_WIDTH / 2 - WALL_THICKNESS / 2, ARM_THICKNESS / 2)))
s3d.cut(arm, s3d.at(rib_tool, on=rib_frames))
mount_frame = s3d.Frame((0, 0, ARM_THICKNESS / 2), normal=(0, 1, 0)).move(x=-MOUNT_HOLE_OFFSET)
s3d.hole(arm, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * MOUNT_HOLE_OFFSET, on=mount_frame))
end_pocket = s3d.at(s3d.box("EndPocket", ARM_THICKNESS / 2, 10, ARM_WIDTH - 2 * WALL_THICKNESS), x=-ARM_LENGTH / 2 + ARM_THICKNESS / 4, z=0)
s3d.cut(arm, end_pocket)