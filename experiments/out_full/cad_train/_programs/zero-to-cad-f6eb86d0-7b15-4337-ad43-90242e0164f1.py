import sand3d as s3d

ARM_LENGTH = 60.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 15.0
CORNER_RADIUS = 5.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 30.0
HOLE_RADIUS = 4.0
HOLE_DEPTH = 12.0
CHAMFER_DISTANCE = 2.0
MOUNT_HOLE_RADIUS = 2.0
MOUNT_HOLE_SPACING = 40.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 2.0
RIB_SPACING = 10.0
RIB_COUNT = int((ARM_WIDTH - RIB_SPACING) // RIB_SPACING)
HOLE_CENTER_X = ARM_LENGTH / 2 - 10.0

base = s3d.extrude("base", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.hole(base, SLOT_WIDTH, depth=ARM_THICKNESS, on=(0, 0)) if False else None
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS)
s3d.cut(base, slot)
s3d.hole(base, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=(HOLE_CENTER_X, 0))
s3d.hole(base, MOUNT_HOLE_RADIUS * 2, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")