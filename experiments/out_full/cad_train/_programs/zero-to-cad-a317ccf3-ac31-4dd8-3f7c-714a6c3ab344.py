import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 120.0
PANEL_THICKNESS = 1.0
RIM_THICKNESS = 10.0
HOLE_DIAMETER = 12.0
HOLE_DEPTH = 0.8
HOLE_SPACING = 20.0
HOLE_COUNT = 5
CONNECTOR_HOLE_DIAMETER = 3.0
CONNECTOR_HOLE_SPACING = 15.0
CONNECTOR_ROWS = 2
RIB_WIDTH = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 0.8
CHAMFER_SIZE = 0.2

inner_width = PANEL_WIDTH - 2 * RIM_THICKNESS
inner_height = PANEL_HEIGHT - 2 * RIM_THICKNESS
notch_radius = 8.0
start_x = -(HOLE_COUNT - 1) * HOLE_SPACING / 2
grid_origin_x = PANEL_WIDTH / 4
grid_origin_y = PANEL_HEIGHT / 4

panel = s3d.box("Panel frame", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.cut(panel, s3d.box("Frame opening", inner_width, inner_height, PANEL_THICKNESS * 3))
notch = s3d.at(s3d.cylinder("Side-entry notch", notch_radius * 2, PANEL_THICKNESS * 2), x=-PANEL_WIDTH / 2 + PANEL_THICKNESS / 2, rx=90)
s3d.cut(panel, notch)
s3d.hole(panel, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[s3d.Frame((start_x + i * HOLE_SPACING, 0, PANEL_THICKNESS)) for i in range(HOLE_COUNT)])
s3d.hole(panel, CONNECTOR_HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, CONNECTOR_ROWS, CONNECTOR_HOLE_SPACING, CONNECTOR_HOLE_SPACING).move(x=grid_origin_x, y=grid_origin_y, z=PANEL_THICKNESS / 2))
rib = s3d.at(s3d.box("Back reinforcing rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), y=-PANEL_HEIGHT / 2 + RIM_THICKNESS + RIB_HEIGHT / 2)
s3d.merge(panel, rib)
s3d.chamfer(panel, CHAMFER_SIZE, edges="side")