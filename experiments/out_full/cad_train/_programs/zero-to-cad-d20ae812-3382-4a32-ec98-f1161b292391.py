import sand3d as s3d

SQUARE_SIZE = 40.0
CIRCULAR_DIAMETER = 30.0
ARM_LENGTH = 80.0
RIB_WIDTH = 10.0
RIB_HEIGHT = 6.0
SLOT_WIDTH = 8.0
SLOT_HEIGHT = 12.0
CHAMFER_DISTANCE = 2.0

arm = s3d.loft("Tapered arm", s3d.at(s3d.rect(SQUARE_SIZE, SQUARE_SIZE), z=0), s3d.at(s3d.circle(CIRCULAR_DIAMETER), z=ARM_LENGTH))
slot = s3d.at(s3d.box("Slot cutter", SLOT_WIDTH, SLOT_HEIGHT, ARM_LENGTH + 2.0), z=-1.0)
s3d.cut(arm, slot)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="end")