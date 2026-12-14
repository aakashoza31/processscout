import sand3d as s3d

BRACKET_LENGTH = 80.0
BRACKET_WIDTH = 40.0
BRACKET_THICKNESS = 8.0
EDGE_MARGIN = 6.0
RIB_BASE = 3.0
RIB_HEIGHT = 4.0
RIB_SPACING = 10.0
RIB_CHAMFER = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0

plate = s3d.box("bracket", BRACKET_LENGTH, BRACKET_WIDTH, BRACKET_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, BRACKET_LENGTH - 2 * HOLE_OFFSET, BRACKET_WIDTH - 2 * HOLE_OFFSET))
rib = s3d.extrude("rib", s3d.rect(RIB_BASE, RIB_BASE), RIB_HEIGHT)
s3d.chamfer(rib, RIB_CHAMFER, edges="side")
rib_frames = s3d.grid(7, 3, RIB_SPACING, RIB_SPACING).move(x=-4, y=-4, z=BRACKET_THICKNESS)
ribs = s3d.at(rib, on=rib_frames)
s3d.join(plate, ribs)