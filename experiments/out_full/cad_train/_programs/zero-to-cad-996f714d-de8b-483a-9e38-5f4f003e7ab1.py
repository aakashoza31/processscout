import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 80.0
BASE_THICKNESS = 6.0
FRAME_OUTER = 70.0
FRAME_INNER = 55.0
FRAME_HEIGHT = 8.0
LIP_OUTER = 50.0
LIP_HEIGHT = 4.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0

base = s3d.at(s3d.box("Assembly", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), z=RIB_HEIGHT)
frame = s3d.extrude("Frame", s3d.rect(FRAME_OUTER, FRAME_OUTER), FRAME_HEIGHT)
s3d.pocket(frame, s3d.rect(FRAME_INNER, FRAME_INNER), depth=FRAME_HEIGHT)
frame = s3d.at(frame, z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, frame)
lip_profile = s3d.rect(LIP_OUTER, LIP_OUTER, chamfer=CHAMFER_SIZE)
lip = s3d.extrude("Lip", lip_profile, LIP_HEIGHT)
lip = s3d.at(lip, z=BASE_THICKNESS + FRAME_HEIGHT + RIB_HEIGHT)
s3d.join(base, lip)
s3d.pocket(base, s3d.slot(SLOT_LENGTH, SLOT_WIDTH), depth=LIP_HEIGHT + BASE_THICKNESS, on=s3d.Frame((0, 0, BASE_THICKNESS + FRAME_HEIGHT + LIP_HEIGHT + RIB_HEIGHT)))
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 2, HOLE_SPACING, 2 * HOLE_SPACING))
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(2, 2, BASE_LENGTH - RIB_WIDTH, BASE_WIDTH - RIB_WIDTH))
s3d.join(base, ribs)