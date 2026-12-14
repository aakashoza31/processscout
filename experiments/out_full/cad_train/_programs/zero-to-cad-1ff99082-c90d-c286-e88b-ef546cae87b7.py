import sand3d as s3d

DIAMETER = 80
PLATE_HEIGHT = 8
TAB_LENGTH = 6
TAB_WIDTH = 2
TAB_HEIGHT = 1.5
HOLE_DIAMETER = 12
TAB_COUNT = 12
TAB_RADIUS = 37

plate = s3d.cylinder("plate", DIAMETER, PLATE_HEIGHT)
s3d.hole(plate, HOLE_DIAMETER)
tabs = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), on=s3d.ring(TAB_COUNT, TAB_RADIUS), z=PLATE_HEIGHT)
s3d.join(plate, tabs)