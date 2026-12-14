import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 6.0
RIB_WIDTH = 20.0
RIB_LENGTH = 60.0
RIB_HEIGHT = 4.0
TAP_HOLE_DIAMETER = 5.0
CLEARANCE_HOLE_DIAMETER = 6.0
HOLE_SPACING = 20.0
NUM_HOLES = 3
EDGE_CLEARANCE = 5.0
CHAMFER_DIST = 0.8

plate = s3d.box("BasePlate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
rib = s3d.extrude("RaisedRib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT - CHAMFER_DIST)
rib = s3d.at(rib, z=PLATE_THICKNESS)
rib_cap = s3d.extrude("RibChamfer", s3d.rect(RIB_WIDTH - 2 * CHAMFER_DIST, RIB_LENGTH - 2 * CHAMFER_DIST), CHAMFER_DIST, taper=45)
rib_cap = s3d.at(rib_cap, z=PLATE_THICKNESS + RIB_HEIGHT - CHAMFER_DIST)
s3d.join(plate, rib, rib_cap)
hole_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING).move(y=PLATE_HEIGHT / 2 - EDGE_CLEARANCE)
s3d.hole(plate, CLEARANCE_HOLE_DIAMETER, on=hole_frames.move(z=PLATE_THICKNESS + RIB_HEIGHT), depth=PLATE_THICKNESS + RIB_HEIGHT + CHAMFER_DIST)
tap_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=plate.face("bottom")).move(y=PLATE_HEIGHT / 2 - EDGE_CLEARANCE)
s3d.hole(plate, TAP_HOLE_DIAMETER, on=tap_frames, depth=PLATE_THICKNESS + CHAMFER_DIST)