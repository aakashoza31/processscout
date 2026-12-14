import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 70.0
SLOT_WIDTH = 5.0
SLOT_SPACING = 15.0
REINF_LENGTH = 60.0
REINF_WIDTH = 30.0
BASE_HEIGHT = 8.0
CHAMFER_DIM = 1.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0
plate = s3d.at(s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=BASE_HEIGHT)
base = s3d.loft("Reinforcement", s3d.at(s3d.rect(PLATE_LENGTH, PLATE_WIDTH)), s3d.at(s3d.rect(REINF_LENGTH, REINF_WIDTH), z=BASE_HEIGHT))
s3d.join(plate, base)
slot_tool = s3d.box("Slot tool", SLOT_LENGTH, SLOT_WIDTH, PLATE_THICKNESS + 2 * CHAMFER_DIM)
s3d.cut(plate, s3d.at(slot_tool, on=s3d.grid(1, 3, 0, SLOT_SPACING).move(z=BASE_HEIGHT + PLATE_THICKNESS / 2)))
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_OFFSET, PLATE_WIDTH - 2 * MOUNT_HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_DIM, edges="top bottom")