import sand3d as s3d

PLATE_SIZE = 60.0
PLATE_THICKNESS = 10.0
CENTRAL_HOLE_DIAMETER = 20.0
CENTRAL_HOLE_DEPTH = 6.0
MOUNTING_HOLE_DIAMETER = 5.0
MOUNTING_HOLE_EDGE_DISTANCE = 8.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.5
RIB_WIDTH = 10.0
RIB_LENGTH = 30.0
RIB_HEIGHT = 4.0

plate = s3d.extrude("plate", s3d.rect(PLATE_SIZE, PLATE_SIZE), PLATE_THICKNESS)
s3d.fillet(plate, FILLET_RADIUS, edges="side")
s3d.hole(plate, CENTRAL_HOLE_DIAMETER, depth=PLATE_THICKNESS)
mounting_hole_offset = PLATE_SIZE / 2 - MOUNTING_HOLE_EDGE_DISTANCE
s3d.hole(plate, MOUNTING_HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * mounting_hole_offset, 2 * mounting_hole_offset))
rib = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(rib, CHAMFER_SIZE, edges="top")
s3d.join(plate, rib)
