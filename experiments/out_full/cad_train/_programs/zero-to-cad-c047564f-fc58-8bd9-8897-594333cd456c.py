import sand3d as s3d

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 80.0
BLOCK_THICKNESS = 20.0
CAVITY_RADIUS = 15.0
CAVITY_DEPTH = 15.0
RIB_WIDTH = 12.0
RIB_THICKNESS = 8.0
RIB_HEIGHT = 10.0
FILLET_RADIUS = 5.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 20.0

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="all")
s3d.pocket(base, s3d.circle(2 * CAVITY_RADIUS), depth=CAVITY_DEPTH, on=base.face("top"))
rib_offset = BLOCK_LENGTH / 2 - CAVITY_RADIUS - RIB_WIDTH / 2 - 5.0
rib = s3d.box("rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib_x_plus = s3d.at(s3d.copy(rib), x=rib_offset, z=BLOCK_THICKNESS)
rib_x_minus = s3d.at(s3d.copy(rib), x=-rib_offset, z=BLOCK_THICKNESS)
rib_y_plus = s3d.at(s3d.copy(rib), y=rib_offset, z=BLOCK_THICKNESS, rz=90)
rib_y_minus = s3d.at(rib, y=-rib_offset, z=BLOCK_THICKNESS, rz=90)
base = s3d.join(base, rib_x_plus, rib_x_minus, rib_y_plus, rib_y_minus)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 2, BLOCK_LENGTH - 2 * HOLE_OFFSET, BLOCK_WIDTH - 2 * HOLE_OFFSET))