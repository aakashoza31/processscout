import sand3d as s3d

BASE_WIDTH = 60.0
BASE_DEPTH = 15.0
BASE_HEIGHT = 6.0
TAB_LENGTH = 25.0
HINGE_THICKNESS = 1.2
RIDGE_WIDTH = 8.0
RIDGE_HEIGHT = 2.0
RIDGE_DEPTH = 3.0
CHAMFER = 0.5
HOLE_OFFSET = 12.0
HOLE_DIAMETER = 3.0
CBORE_DIAMETER = 5.5
CBORE_DEPTH = 2.0

body = s3d.box("body", BASE_WIDTH + TAB_LENGTH, BASE_DEPTH, BASE_HEIGHT)
slot = s3d.at(s3d.box("hinge_slot", HINGE_THICKNESS, BASE_HEIGHT, BASE_DEPTH), x=18.1, z=3.0)
s3d.cut(body, slot)
ridge = s3d.at(s3d.box("ridge", RIDGE_WIDTH, RIDGE_DEPTH, RIDGE_HEIGHT), x=38.5, z=BASE_HEIGHT)
s3d.join(body, ridge)
s3d.chamfer(body, CHAMFER, angle=30)
s3d.hole(body, HOLE_DIAMETER, cbore=(CBORE_DIAMETER, CBORE_DEPTH), on=[(-24.5, -4.5), (-24.5, 4.5)])