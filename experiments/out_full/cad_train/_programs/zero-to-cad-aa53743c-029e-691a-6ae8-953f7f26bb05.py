import sand3d as s3d

CAP_WIDTH = 80.0
CAP_HEIGHT = 60.0
CAP_THICKNESS = 3.0
CORNER_CHAMFER = 0.5
MOUNT_HOLE_DIA = 8.0
VENT_HOLE_DIA = 4.0
VENT_ROWS = 4
VENT_COLS = 5
VENT_SPACING_X = 12.0
VENT_SPACING_Y = 10.0
LIP_INSET = 6.0
LIP_HEIGHT = 2.0

lip_width = CAP_WIDTH - 2 * LIP_INSET
lip_depth = CAP_HEIGHT - 2 * LIP_INSET
cap = s3d.extrude("Cap", s3d.rect(CAP_WIDTH, CAP_HEIGHT, chamfer=CORNER_CHAMFER), CAP_THICKNESS)
s3d.hole(cap, MOUNT_HOLE_DIA)
s3d.hole(cap, VENT_HOLE_DIA, on=s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING_X, VENT_SPACING_Y))
lip = s3d.extrude("Raised lip", s3d.rect(lip_width, lip_depth, chamfer=CORNER_CHAMFER), LIP_HEIGHT)
s3d.join(cap, s3d.at(lip, z=CAP_THICKNESS))