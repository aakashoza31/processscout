import sand3d as s3d

PLATE_WIDTH = 160.0
PLATE_HEIGHT = 160.0
WING_THICKNESS = 5.0
CENTER_WIDTH = 60.0
CENTER_THICKNESS = 25.0
HOLE_DIAMETER = 6.5

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, WING_THICKNESS)
center = s3d.at(s3d.box("CentralSection", CENTER_WIDTH, PLATE_HEIGHT, CENTER_THICKNESS), z=0)
s3d.join(plate, center)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 35.0).move(y=70.0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 95.0).move(y=60.0))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 95.0).move(y=-60.0))