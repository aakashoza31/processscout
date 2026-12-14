import sand3d as s3d

WIDTH = 60.0
DEPTH = 60.0
THICKNESS = 0.5
CUTOUT_RADIUS = 20.0
HOLE_SPACING = 30.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 0.4
TAB_WIDTH = 20.0
TAB_HEIGHT = 5.0
CHAMFER = 0.1

plate = s3d.extrude("Plate", s3d.poly([(-WIDTH / 2, -DEPTH / 2), (WIDTH / 2, -DEPTH / 2), (WIDTH / 2, DEPTH / 2), (TAB_WIDTH / 2, DEPTH / 2), (TAB_WIDTH / 2, DEPTH / 2 + TAB_HEIGHT), (-TAB_WIDTH / 2, DEPTH / 2 + TAB_HEIGHT), (-TAB_WIDTH / 2, DEPTH / 2), (-WIDTH / 2, DEPTH / 2)]), THICKNESS)
s3d.chamfer(plate, CHAMFER, angle=1)
s3d.hole(plate, CUTOUT_RADIUS * 2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(4, HOLE_SPACING, start=0, angle=360), cbore=(CBORE_DIAMETER, CBORE_DEPTH))