import sand3d as s3d
PLATE_SIZE = 80.0
PLATE_THICKNESS = 10.0
OCTAGON_DIAMETER = 30.0
CHAMFER_DISTANCE = 0.5
plate = s3d.extrude("Plate", s3d.rect(PLATE_SIZE, PLATE_SIZE), PLATE_THICKNESS)
s3d.hole(plate, OCTAGON_DIAMETER, on=(0, 0))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")