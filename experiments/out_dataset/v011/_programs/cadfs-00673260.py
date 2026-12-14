import sand3d as s3d

OUTER_DIAMETER = 45.0
INNER_DIAMETER = 40.0
TUBE_LENGTH = 90.932
TUBE_OFFSET = 25.4
SIDE_HOLE_DIAMETER = 35.0
SIDE_HOLE_CENTER = -23.0

# The original tube's axial interval, translated so the finished bounds are centred on X.
source_x_shift = TUBE_LENGTH / 2 - TUBE_OFFSET
port_x = -source_x_shift

tube = s3d.at(s3d.tube("Tube", OUTER_DIAMETER, INNER_DIAMETER, TUBE_LENGTH), ry=90, x=-TUBE_LENGTH / 2, z=OUTER_DIAMETER / 2)
s3d.hole(tube, SIDE_HOLE_DIAMETER, depth=OUTER_DIAMETER * 2, on=s3d.Frame((port_x, SIDE_HOLE_CENTER, OUTER_DIAMETER / 2), normal=(0, 0, 1)))