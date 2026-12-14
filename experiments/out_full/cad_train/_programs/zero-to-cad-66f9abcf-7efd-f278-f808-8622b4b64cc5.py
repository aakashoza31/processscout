import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 40.0
PANEL_THICKNESS = 4.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 5.0
HOLE_COUNT = 10
EDGE_MARGIN = 10.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 4.0

plate = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, angle=30)
rib_x = s3d.at(s3d.box("Rib X", RIB_WIDTH, PANEL_WIDTH, RIB_HEIGHT), z=PANEL_THICKNESS)
rib_y = s3d.at(s3d.box("Rib Y", RIB_WIDTH, PANEL_HEIGHT, RIB_HEIGHT), z=PANEL_THICKNESS + RIB_HEIGHT)
s3d.join(plate, rib_x, rib_y)
spacing = (PANEL_WIDTH - 2 * EDGE_MARGIN) / (HOLE_COUNT - 1)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, spacing, 0))