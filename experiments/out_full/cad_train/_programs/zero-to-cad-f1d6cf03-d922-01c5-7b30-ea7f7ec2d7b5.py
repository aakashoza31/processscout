import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 8.0
CORNER_FILLET_RADIUS = 5.0
CHAMFER_DISTANCE = 0.5
HOLE_SIDE = 8.0
HOLE_SPACING_X = 20.0
HOLE_SPACING_Y = 20.0
ROWS = 3
COLS = 3

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")
tool = s3d.extrude("pentagonal cutter", s3d.polygon(5, HOLE_SIDE), PLATE_THICKNESS + 2 * CHAMFER_DISTANCE)
tool = s3d.at(tool, z=-CHAMFER_DISTANCE, rz=90)
frames = s3d.grid(COLS, ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=40, y=40)
tool = s3d.at(tool, on=frames)
s3d.cut(plate, tool)