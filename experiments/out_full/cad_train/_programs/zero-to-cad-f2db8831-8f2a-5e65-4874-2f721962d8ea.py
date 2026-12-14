import sand3d as s3d
import math

CYL_LENGTH = 60.0
CYL_RADIUS = 15.0
FLANGE_THICKNESS = 8.0
FLANGE_RADIUS = 30.0
DRAFT_ANGLE_DEG = 2.0
BORE_DIAMETER = 5.0
GROOVE_RADIUS = 12.0
GROOVE_WIDTH = 2.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 10.0
CHAMFER_DIST = 1.0

body = s3d.cylinder("Body", CYL_RADIUS * 2, CYL_LENGTH)
flange = s3d.at(s3d.cylinder("Flange", FLANGE_RADIUS * 2, FLANGE_THICKNESS), z=CYL_LENGTH)
body = s3d.join(body, flange)
s3d.chamfer(body, CHAMFER_DIST, angle=DRAFT_ANGLE_DEG)
s3d.hole(body, BORE_DIAMETER)
groove = s3d.at(s3d.cylinder("Groove cutter", GROOVE_RADIUS * 2, GROOVE_WIDTH), x=GROOVE_WIDTH / 2, y=CYL_RADIUS - GROOVE_RADIUS, z=CYL_LENGTH / 2, ry=90)
s3d.cut(body, groove)
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, CYL_RADIUS * 2), y=SLOT_OFFSET, z=CYL_RADIUS)
s3d.cut(body, slot)
slot2 = s3d.at(s3d.box("Slot cutter negative", SLOT_LENGTH, SLOT_WIDTH, CYL_RADIUS * 2), y=-SLOT_OFFSET, z=CYL_RADIUS)
s3d.cut(body, slot2)
