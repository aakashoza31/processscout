import sand3d as s3d

CAP_LENGTH = 80.0
CAP_WIDTH = 50.0
CAP_THICKNESS = 12.0
TAB_LENGTH = 10.0
TAB_WIDTH = 20.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 8.0
SLOT_DEPTH = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_Z = 6.0

plate = s3d.at(s3d.box("plate", CAP_LENGTH, CAP_WIDTH, CAP_THICKNESS), x=-TAB_LENGTH / 2.0)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, CAP_THICKNESS), x=CAP_LENGTH / 2.0)
body = s3d.join(plate, tab)
s3d.pocket(body, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), depth=SLOT_DEPTH, on=body.face("top"))
side_low = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
side_high = s3d.Frame((0, 0, CAP_THICKNESS), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, on=[side_low, side_high])
s3d.chamfer(body, CHAMFER_DISTANCE, angle=30)