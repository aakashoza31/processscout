import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 120.0
PLATE_THICKNESS = 5.0
CENTRAL_HOLE_DIA = 30.0
M1_HOLE_DIA = 1.2
HOLE_COUNT = 6
HOLE_SPACING = 12.0
EDGE_CHAMFER = 0.8
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
TAB_RADIUS = 5.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=EDGE_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, M1_HOLE_DIA, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(y=-PLATE_HEIGHT / 2 + 20.0))
s3d.pocket(plate, s3d.rect(TAB_WIDTH, TAB_HEIGHT), depth=PLATE_THICKNESS / 2, on=s3d.Frame((0, PLATE_HEIGHT / 2 - TAB_HEIGHT / 2 - 10.0, 0), normal=(0, 0, -1)))
relief = s3d.cylinder("ReliefTool", TAB_RADIUS * 2, PLATE_THICKNESS / 2)
s3d.cut(plate, s3d.at(relief, x=TAB_WIDTH / 2 + TAB_RADIUS + 5.0, y=PLATE_HEIGHT / 2 - TAB_HEIGHT / 2 - 10.0, z=0))