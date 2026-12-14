import sand3d as s3d

PLATE_LEN = 100.0
PLATE_WID = 80.0
PLATE_THK = 5.0
PAD_LEN = 40.0
PAD_WID = 30.0
PAD_EXTRA_THK = 2.0
BRACKET_FILLET = 2.0
CHAMFER_DIST = 1.0
HOLE_DIA = 5.0
HOLE_OFFSET = 12.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_LEN, PLATE_WID, r=BRACKET_FILLET), PLATE_THK)
pad = s3d.extrude("Pad", s3d.rect(PAD_LEN, PAD_WID, r=BRACKET_FILLET), PAD_EXTRA_THK, on=plate.face("top"))
s3d.chamfer(pad, CHAMFER_DIST, edges="top")
s3d.join(plate, pad)
s3d.hole(plate, HOLE_DIA, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))