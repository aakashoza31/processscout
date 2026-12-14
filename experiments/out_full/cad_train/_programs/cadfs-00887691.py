import sand3d as s3d

PANEL_WIDTH = 30.0
PANEL_HEIGHT = 55.0
PANEL_THICKNESS = 1.0
PANEL_DEPTH_OFFSET = 25.0
WINDOW_WIDTH = 21.5
WINDOW_HEIGHT = 28.5
HOLE_DIAMETER = 4.0
RETURN_THICKNESS = 1.0
RETURN_DEPTH = 36.0
RETURN_LIP_WIDTH = 4.0
RETURN_BOTTOM = -1.0

plate = s3d.box("Bracket", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.pocket(plate, s3d.rect(WINDOW_WIDTH, WINDOW_HEIGHT), depth=PANEL_THICKNESS, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 40))
plate = s3d.transform(plate, x=0, y=-17, z=28.5, rx=90)
wall = s3d.box("Return wall", RETURN_THICKNESS, RETURN_DEPTH, PANEL_HEIGHT+1)
wall = s3d.transform(wall, x=14.5, y=0, z=0)
lip = s3d.box("Return lip", RETURN_LIP_WIDTH, RETURN_DEPTH, 1)
lip = s3d.transform(lip, x=17, y=0, z=0)
s3d.join(plate, wall, lip)
s3d.chamfer(plate, 1.0, angle=35)
plate = s3d.transform(plate, x=-2, y=0, z=-0.5)
