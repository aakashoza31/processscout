import sand3d as s3d

HANDLE_LENGTH = 80.0
BODY_WIDTH = 40.0
BODY_HEIGHT = 20.0
LIP_DEPTH = 12.0
LIP_HEIGHT = 8.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 4.0
SLOT_DEPTH = 3.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0
HOLE_DIAMETER = 2.5
FILLET_RADIUS = 0.5

body = s3d.extrude("handle", s3d.rect(BODY_WIDTH, HANDLE_LENGTH), BODY_HEIGHT)
slot_z = BODY_HEIGHT / 2 + LIP_HEIGHT / 2
end_face = s3d.Frame((0, HANDLE_LENGTH / 2, slot_z), normal=(0, 1, 0), up=(0, 0, 1))
s3d.pocket(body, s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), SLOT_DEPTH, on=end_face)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, 0, slot_z), normal=(0, 1, 0), up=(0, 0, 1)))