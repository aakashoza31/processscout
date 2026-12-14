import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
WALL_THICKNESS = 1.0
CAVITY_SIZE = 30.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 10.0
CHAMFER_SIZE = 0.5

tray = s3d.extrude("ShellPlate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.pocket(tray, s3d.rect(PLATE_LENGTH - 2 * WALL_THICKNESS, PLATE_WIDTH - 2 * WALL_THICKNESS), depth=PLATE_THICKNESS - WALL_THICKNESS, on=tray.face("top"))
margin = CAVITY_SIZE / 2 + HOLE_CLEARANCE
top_y = PLATE_WIDTH / 2 - margin
bottom_y = -top_y
offset_x = margin / 2
left_x = -PLATE_LENGTH / 2 + margin
right_x = PLATE_LENGTH / 2 - margin
s3d.hole(tray, HOLE_DIAMETER, on=[(offset_x, top_y), (-offset_x, top_y), (offset_x, bottom_y), (-offset_x, bottom_y), (left_x, 0), (right_x, 0)])
s3d.chamfer(tray, CHAMFER_SIZE, edges="side", angle=1.0)