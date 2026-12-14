import sand3d as s3d

PANEL_LENGTH = 80.0
PANEL_WIDTH = 40.0
PANEL_THICKNESS = 5.0
EDGE_FILLET_RADIUS = 1.0
EDGE_CHAMFER = 0.3
TAB_WIDTH = 20.0
TAB_HEIGHT = 10.0
HOLE_DIAMETER = 5.0
NUM_HOLE_ARRAY = 6
HOLE_EDGE_MARGIN = 10.0
MOUNT_HOLE_DIAMETER = 6.0
MOUNT_MARGIN = 8.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 2.0
RIB_SPACING = 10.0

panel = s3d.extrude("Panel", s3d.poly([(-40,-20),(40,-20),(40,10),(10,10),(10,20),(-10,20),(-10,10),(-40,10)], fillet=EDGE_FILLET_RADIUS), PANEL_THICKNESS)
s3d.chamfer(panel, EDGE_CHAMFER, edges="bottom")
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(NUM_HOLE_ARRAY, 1, (PANEL_LENGTH-2*HOLE_EDGE_MARGIN)/(NUM_HOLE_ARRAY-1)))
s3d.hole(panel, MOUNT_HOLE_DIAMETER, on=[(-32,-12),(32,-12)])
ribs = s3d.at(s3d.box("rib recess", RIB_WIDTH, RIB_HEIGHT, 0.5), z=-0.25)
s3d.pocket(panel, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=0.5, on=s3d.grid(3, 1, RIB_SPACING).move(x=-32))