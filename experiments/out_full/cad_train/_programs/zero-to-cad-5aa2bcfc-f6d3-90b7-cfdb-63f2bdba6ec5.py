import sand3d as s3d

LENGTH = 80
WIDTH = 30
THICKNESS = 8
SLOT_WIDTH = 6
SLOT_LENGTH = 25
SLOT_PITCH = 12
MOUNT_X = 30
NOTCH_D = 6
EDGE_BEVEL = 0.5

plate = s3d.box("plate", LENGTH, WIDTH, THICKNESS)
s3d.hole(plate, NOTCH_D, on=[(-MOUNT_X, -WIDTH / 2), (MOUNT_X, -WIDTH / 2), (-MOUNT_X, WIDTH / 2), (MOUNT_X, WIDTH / 2)])
slots = s3d.at(s3d.extrude("slot_tool", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS), on=s3d.grid(4, 1, SLOT_PITCH))
s3d.cut(plate, slots)
s3d.chamfer(plate, EDGE_BEVEL, edges="top")