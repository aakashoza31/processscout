import sand3d as s3d

BODY_LENGTH = 80.0
BODY_DIAMETER = 30.0
SET_SCREW_CAVITY_DIAMETER = 8.0
SET_SCREW_HEAD_DIAMETER = 12.0
SET_SCREW_HEAD_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_HOLE_SPACING = 30.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 30.0
SLOT_EDGE_RADIUS = 2.0
CHAMFER_SIZE = 1.0
FILLET_RADIUS = 1.5

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
s3d.chamfer(body, CHAMFER_SIZE, edges="top bottom", angle=30)
mount_frames = [s3d.Frame((0, 0, BODY_LENGTH / 2 - MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0)), s3d.Frame((0, 0, BODY_LENGTH / 2 + MOUNT_HOLE_SPACING / 2), normal=(1, 0, 0))]
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=mount_frames, depth=BODY_DIAMETER + 2 * CHAMFER_SIZE)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH, r=SLOT_EDGE_RADIUS), SLOT_WIDTH + CHAMFER_SIZE)
slot = s3d.at(slot, x=BODY_DIAMETER / 2 - SLOT_WIDTH / 2 - CHAMFER_SIZE, y=0, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, slot)
recess = s3d.cylinder("set screw cutter", SET_SCREW_HEAD_DIAMETER, BODY_DIAMETER + 2 * CHAMFER_SIZE)
recess = s3d.at(recess, x=-(BODY_DIAMETER + 2 * CHAMFER_SIZE) / 2, y=BODY_LENGTH * 0.2, z=BODY_LENGTH / 2, ry=90)
s3d.cut(body, recess)
