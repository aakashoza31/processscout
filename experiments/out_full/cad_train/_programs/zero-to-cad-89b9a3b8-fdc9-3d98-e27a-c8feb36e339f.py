import sand3d as s3d
PLATE_LEN = 80.0
PLATE_WID = 50.0
PLATE_THK = 6.0
WEB_WIDTH = 12.0
WEB_EXTRA = 4.0
FILLET_R = 2.0
CHAMFER_D = 1.0
HOLE_D = 5.0
HOLE_OFFSET = 10.0
CENTRAL_HOLE_D = 6.0
POCKET_LEN = 30.0
POCKET_WID = 20.0
POCKET_DEPTH = 4.0
WEB_HEIGHT = PLATE_THK + WEB_EXTRA
plate = s3d.extrude("parametric_part", s3d.rect(PLATE_LEN, PLATE_WID, chamfer=CHAMFER_D), PLATE_THK)
web = s3d.extrude("web", s3d.rect(PLATE_LEN, WEB_WIDTH, r=FILLET_R), WEB_HEIGHT)
s3d.join(plate, web)
s3d.hole(plate, HOLE_D, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))
s3d.hole(plate, CENTRAL_HOLE_D)
s3d.pocket(plate, s3d.rect(POCKET_LEN, POCKET_WID), depth=POCKET_DEPTH, on=plate.face("top"))