import sand3d as s3d

LENGTH = 80.0
WIDTH = 40.0
THICKNESS = 2.0
HOLE_DIA = 5.0
HOLE_SPACING = 20.0
HOLE_OFFSET = 15.0
CORNER_FILLET = 0.8
CHAMFER_DIST = 0.5

plate = s3d.box("Plate", LENGTH, WIDTH, THICKNESS)
s3d.chamfer(plate, CHAMFER_DIST, edges="side")
s3d.fillet(plate, CORNER_FILLET, edges="chamfer")
s3d.hole(plate, HOLE_DIA, on=[(-LENGTH / 2 + HOLE_OFFSET, WIDTH / 2), (LENGTH / 2 - HOLE_OFFSET, WIDTH / 2), (0, WIDTH / 2 + HOLE_SPACING / 2), (0, WIDTH / 2 - HOLE_SPACING / 2)])