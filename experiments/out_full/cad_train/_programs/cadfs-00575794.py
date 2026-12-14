import sand3d as s3d
SIDE = 152.4
THICKNESS = 50.8
HOLE_RADIUS = 57.15
plate = s3d.box("Plate", SIDE, SIDE, THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2)