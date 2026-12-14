import sand3d as s3d
import math

FACE_THICKNESS = 8.0
OUTER_RADIUS_FRONT = 30.0
OUTER_RADIUS_BACK = 40.0
CENTER_OFFSET = 10.0
CENTRAL_HOLE_DIA = 12.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_SPACING = 40.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
CHAMFER_SIZE = 0.8

front = s3d.at(s3d.circle(OUTER_RADIUS_FRONT * 2), x=-CENTER_OFFSET, z=0)
back = s3d.at(s3d.circle(OUTER_RADIUS_BACK * 2), x=0, z=FACE_THICKNESS)
jaw = s3d.loft("jaw", front, back)
s3d.hole(jaw, CENTRAL_HOLE_DIA, on=(-CENTER_OFFSET/2, 0))
slots = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, SLOT_DEPTH + FACE_THICKNESS), x=-OUTER_RADIUS_FRONT/2 - CENTER_OFFSET/2, z=FACE_THICKNESS-SLOT_DEPTH)
slot2 = s3d.at(s3d.copy(slots), x=OUTER_RADIUS_FRONT/2 - CENTER_OFFSET/2)
s3d.cut(jaw, slots, slot2)
mount_frames = [s3d.Frame((-5, -MOUNT_SPACING/2, FACE_THICKNESS/2), normal=(1,0,0)), s3d.Frame((-5, MOUNT_SPACING/2, FACE_THICKNESS/2), normal=(1,0,0))]
s3d.hole(jaw, MOUNT_HOLE_DIA, on=mount_frames)
s3d.chamfer(jaw, CHAMFER_SIZE, angle=20)