import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 80.0
PLATE_THICKNESS = 5.0
CORNER_RADIUS = 2.0
RIB_LENGTH = 60.0
RIB_WIDTH = 30.0
RIB_HEIGHT = 8.0
RIB_CUTOUT_DIAMETER = 15.0
HOLE_DIAMETER = 5.0
HOLE_CLEARANCE = 0.5
HOLE_PATTERN_RADIUS = 35.0
NUM_HOLES = 6
STIFFENER_THICKNESS = 2.0
STIFFENER_WIDTH = 4.0
STIFFENER_SPACING = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
rib = s3d.extrude("rib", s3d.rect(RIB_LENGTH, RIB_WIDTH), RIB_HEIGHT)
rib = s3d.hole(rib, RIB_CUTOUT_DIAMETER)
rib = s3d.at(rib, z=PLATE_THICKNESS)
s3d.join(plate, rib)
stiffener_length = PLATE_LENGTH - 2 * STIFFENER_SPACING
stiffener_offset = PLATE_LENGTH / 2 - STIFFENER_SPACING - STIFFENER_WIDTH / 2
stiffeners = s3d.extrude("stiffener", s3d.rect(STIFFENER_WIDTH, stiffener_length), STIFFENER_THICKNESS)
stiffeners = s3d.at(stiffeners, x=-stiffener_offset, z=-STIFFENER_THICKNESS)
stiffener_right = s3d.at(s3d.copy(stiffeners), x=stiffener_offset)
s3d.join(plate, stiffeners, stiffener_right)
s3d.hole(plate, HOLE_DIAMETER + 2 * HOLE_CLEARANCE, depth=PLATE_THICKNESS + RIB_HEIGHT + 2 * STIFFENER_THICKNESS, on=s3d.ring(NUM_HOLES, HOLE_PATTERN_RADIUS))