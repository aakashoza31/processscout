import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 60.0
BASE_THICKNESS = 5.0
RIM_HEIGHT = 8.0
RIM_THICKNESS = 4.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
CHAMFER_DISTANCE = 0.5

INNER_LENGTH = BASE_LENGTH - 2 * RIM_THICKNESS
INNER_WIDTH = BASE_WIDTH - 2 * RIM_THICKNESS
TOTAL_HEIGHT = BASE_THICKNESS + RIM_HEIGHT
tray = s3d.extrude("Tray", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
rim = s3d.extrude("Rim", s3d.rect(BASE_LENGTH, BASE_WIDTH), RIM_HEIGHT, on=tray.face("top"))
s3d.join(tray, rim)
s3d.pocket(tray, s3d.rect(INNER_LENGTH, INNER_WIDTH), depth=RIM_HEIGHT, on=tray.face("top"))
s3d.chamfer(tray, CHAMFER_DISTANCE, edges="bottom")
s3d.chamfer(tray, CHAMFER_DISTANCE, edges="top")
s3d.hole(tray, HOLE_DIAMETER, on=s3d.grid(1, 3, 0, HOLE_SPACING).move(x=0, y=-HOLE_SPACING))