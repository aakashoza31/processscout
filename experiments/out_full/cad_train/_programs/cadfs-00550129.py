import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 3.0
CHAMFER_WIDTH = 1.0
HOLE_DIAMETER = 3.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS, taper=0)
plate = s3d.chamfer(plate, CHAMFER_WIDTH, edges="bottom")
s3d.hole(plate, HOLE_DIAMETER, on=[(-10.0, 35.0), (17.9, 35.0), (23.0, -16.8), (-25.2, -15.8), (-45.0, -35.0), (-27.0, 37.0), (27.0, 37.0), (45.0, -35.0)])