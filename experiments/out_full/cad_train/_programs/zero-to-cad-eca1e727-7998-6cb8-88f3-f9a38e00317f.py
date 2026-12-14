import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BASE_CHAMFER = 1.0
FRAME_BASE = 50.0
FRAME_HEIGHT = 12.0
FRAME_THICKNESS = 8.0
FRAME_CHAMFER = 0.5
SLOT_WIDTH = 8.0
SLOT_LENGTH = 40.0
SCREW_CLEARANCE = 4.5
RIB_LENGTH = 60.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 3.0
CUTTER_EXTRA_DEPTH = BASE_THICKNESS + RIB_HEIGHT + FRAME_THICKNESS

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, chamfer=BASE_CHAMFER), BASE_THICKNESS)
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH, chamfer=FRAME_CHAMFER), RIB_HEIGHT), z=BASE_THICKNESS)
s3d.join(base, rib)
frame_profile = s3d.poly([(-FRAME_BASE / 2, 0), (0, FRAME_HEIGHT), (FRAME_BASE / 2, 0)], chamfer=FRAME_CHAMFER)
frame = s3d.at(s3d.extrude("frame", frame_profile, FRAME_THICKNESS), z=BASE_THICKNESS + RIB_HEIGHT)
s3d.join(base, frame)
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=FRAME_THICKNESS + CUTTER_EXTRA_DEPTH, on=base.face("top"))
s3d.hole(base, SCREW_CLEARANCE, on=[(-SLOT_LENGTH / 2, 0), (SLOT_LENGTH / 2, 0), (0, 0)])