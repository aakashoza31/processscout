import sand3d as s3d

WIDTH = 80.0
DEPTH = 60.0
THICKNESS = 5.0
EDGE_FILLET = 2.0
HOLE_OFFSET = 10.0
HOLE_DIAMETER = 6.8
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_LENGTH = 80.0

plate = s3d.extrude("Plate", s3d.rect(WIDTH, DEPTH), THICKNESS)
s3d.fillet(plate, EDGE_FILLET, edges="top")
rib = s3d.at(s3d.box("Underside rib", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(plate, rib)
holes = s3d.grid(2, 2, WIDTH - 2 * HOLE_OFFSET, DEPTH - 2 * HOLE_OFFSET)
s3d.hole(plate, HOLE_DIAMETER, on=holes)