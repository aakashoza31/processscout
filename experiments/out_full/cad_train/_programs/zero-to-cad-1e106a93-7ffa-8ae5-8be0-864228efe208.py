import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 30.0
SHEET_THICKNESS = 2.0
HINGE_REGION_WIDTH = 6.0
LEG_LEN = 35.0
LEG_HEIGHT = 12.0
CLEARANCE_HOLE_DIA = 10.0
SLOT_PITCH = 8.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 3.0
TIP_CHAMFER = 0.5

clip = s3d.extrude("Clip", s3d.poly([
    (-17.5, -9.0),
    (17.0, -9.0),
    (17.5, -8.5),
    (17.5, 2.5),
    (17.0, 3.0),
    (6.5, 3.0),
    (6.5, 9.0),
    (-17.5, 9.0),
]), SHEET_THICKNESS)
s3d.hole(clip, CLEARANCE_HOLE_DIA, on=(-5.5, 6.0))
slots = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), SHEET_THICKNESS)
clip = s3d.cut(clip, s3d.at(slots, on=s3d.grid(3, 1, SLOT_PITCH).move(x=-5.5, y=-3.0)))