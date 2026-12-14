import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
BORDER_THICKNESS = 5.0
BORDER_HEIGHT = 8.0
SCREW_HOLE_DIAMETER = 4.0
CHAMFER_SIZE = 0.5
tray = s3d.extrude("tray", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS + BORDER_HEIGHT)
s3d.pocket(tray, s3d.rect(BASE_LENGTH - 2 * BORDER_THICKNESS, BASE_WIDTH - 2 * BORDER_THICKNESS), depth=BORDER_HEIGHT + CHAMFER_SIZE, on=tray.face("top"))
s3d.chamfer(tray, CHAMFER_SIZE, edges="top")
x_pitch = (BASE_LENGTH - 2 * BORDER_THICKNESS - 2 * SCREW_HOLE_DIAMETER) / 3 + SCREW_HOLE_DIAMETER
y_offset = (BASE_WIDTH - 2 * BORDER_THICKNESS) / 2 + BORDER_THICKNESS / 2
s3d.hole(tray, SCREW_HOLE_DIAMETER, on=s3d.grid(4, 1, x_pitch).move(y=y_offset))
s3d.hole(tray, SCREW_HOLE_DIAMETER, on=s3d.grid(4, 1, x_pitch).move(y=-y_offset))