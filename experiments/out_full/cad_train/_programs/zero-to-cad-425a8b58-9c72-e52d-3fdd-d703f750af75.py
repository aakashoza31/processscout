import sand3d as s3d

PANEL_WIDTH = 100
PANEL_HEIGHT = 60
PANEL_THICKNESS = 2
HOLE_DIAMETER = 3.7
HOLE_COUNT = 12
EDGE_MARGIN = 10
RIB_HEIGHT = 5
RIB_THICKNESS = 3
CHAMFER_SIZE = 0.2

hole_spacing = (PANEL_WIDTH - 2 * EDGE_MARGIN) / (HOLE_COUNT - 1)
groove_width = PANEL_WIDTH * 0.6
groove_thickness = RIB_THICKNESS * 0.6
groove_depth = RIB_HEIGHT / 2
cutter_extra_depth = CHAMFER_SIZE

panel = s3d.box("panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.hole(panel, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, hole_spacing, 0).move(x=-(PANEL_WIDTH / 2) + EDGE_MARGIN))
rib = s3d.at(s3d.box("rib", PANEL_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=PANEL_THICKNESS)
s3d.join(panel, rib)
groove = s3d.at(s3d.box("groove cutter", groove_width, groove_thickness, groove_depth + cutter_extra_depth), z=PANEL_THICKNESS + RIB_HEIGHT - (groove_depth + cutter_extra_depth) / 2)
s3d.cut(panel, groove)
s3d.chamfer(panel, CHAMFER_SIZE, edges="top")