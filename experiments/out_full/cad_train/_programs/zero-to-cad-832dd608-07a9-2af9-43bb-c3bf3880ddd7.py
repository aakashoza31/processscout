import sand3d as s3d

PLATE_DIAMETER = 80.0
PLATE_THICKNESS = 5.0
PENTAGON_SIDE = 6.0
HOLE_PATTERN_RADIUS = 30.0
NUM_PENTAGON_HOLES = 12
CENTRAL_HUB_DIAMETER = 20.0
CENTRAL_HUB_HEIGHT = 3.0

plate = s3d.cylinder("Plate", PLATE_DIAMETER, PLATE_THICKNESS)
hub = s3d.cylinder("Hub", CENTRAL_HUB_DIAMETER, CENTRAL_HUB_HEIGHT)
s3d.join(plate, hub)
cutter = s3d.extrude("Pentagonal cutter", s3d.polygon(5, PENTAGON_SIDE), PLATE_THICKNESS * 3, both=True)
s3d.cut(plate, s3d.at(cutter, on=s3d.ring(NUM_PENTAGON_HOLES, HOLE_PATTERN_RADIUS)))