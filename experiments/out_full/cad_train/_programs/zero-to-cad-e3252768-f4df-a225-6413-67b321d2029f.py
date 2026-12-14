import sand3d as s3d

PLATE_SIZE = 80.0
PLATE_THICKNESS = 8.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 15.0
HOLE_DEPTH = 4.0
CHAMFER_DISTANCE = 0.8
TRIANGLE_HOLE_SIDES = [40.0, 30.0, 20.0]

plate = s3d.at(s3d.box("result", PLATE_SIZE, PLATE_SIZE, PLATE_THICKNESS), y=-10.045)
s3d.pocket(plate, s3d.polygon(3, TRIANGLE_HOLE_SIDES[0]), depth=HOLE_DEPTH, on=plate.face("top").turn(rz=60))
tab = s3d.at(s3d.extrude("triangular_tab", s3d.polygon(3, TAB_WIDTH), PLATE_THICKNESS), y=PLATE_SIZE / 2 + TAB_HEIGHT / 2 - 10.045, z=4, rz=60)
result = s3d.join(plate, tab)
s3d.chamfer(result, CHAMFER_DISTANCE, edges="side")