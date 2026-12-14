import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_HEIGHT = 10.0
PLATE_CORNER_RADIUS = 3.0
SOCKET_WIDTH = 30.0
SOCKET_DEPTH = 20.0
SOCKET_HEIGHT = 8.0
SOCKET_OFFSET_X = 20.0
SOCKET_OFFSET_Y = 15.0
LATTICE_SPACING = 12.0
LATTICE_DIAMETER = 2.0
LATTICE_MARGIN = 5.0

plate = s3d.box("Mount", PLATE_WIDTH, PLATE_DEPTH, PLATE_HEIGHT)
s3d.fillet(plate, PLATE_CORNER_RADIUS)
socket = s3d.at(s3d.box("socket cutter", SOCKET_WIDTH, SOCKET_DEPTH, SOCKET_HEIGHT), x=SOCKET_OFFSET_X, y=SOCKET_OFFSET_Y)
s3d.cut(plate, socket)
rod_length = (PLATE_DEPTH - 2 * LATTICE_MARGIN) / 2
x_rods = s3d.at(s3d.cylinder("X lattice cutter", LATTICE_DIAMETER, rod_length), x=5, y=17.5, z=0, rx=90)
x_rods = [x_rods, s3d.at(s3d.cylinder("X lattice cutter 2", LATTICE_DIAMETER, rod_length), x=17, y=17.5, rx=90), s3d.at(s3d.cylinder("X lattice cutter 3", LATTICE_DIAMETER, rod_length), x=29, y=17.5, rx=90)]
s3d.cut(plate, x_rods)
