import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
CORNER_FILLET_RADIUS = 5.0
NOTCH_WIDTH = 20.0
NOTCH_DEPTH = 5.0
MAIN_HOLE_DIAMETER = 2.0
CONNECTOR_HOLE_DIAMETER = 3.0
MARGIN = 8.0
EDGE_CHAMFER = 0.5
GRID_SPACING = 20.0
GRID_ROWS = 3
GRID_COLS = 3

# Seven evenly spaced hole centres along the panel's diagonal, relative to its centre.
DIAGONAL_HOLE_POINTS = [(-32.0, -22.0), (-21.33, -13.33), (-10.67, -4.67), (0.0, 0.0), (10.67, 4.67), (21.33, 13.33), (32.0, 22.0)]

panel = s3d.extrude("Panel", s3d.rect(PANEL_WIDTH, PANEL_HEIGHT, r=CORNER_FILLET_RADIUS), PANEL_THICKNESS)
s3d.chamfer(panel, EDGE_CHAMFER)
s3d.pocket(panel, s3d.rect(NOTCH_WIDTH, NOTCH_DEPTH), depth=PANEL_THICKNESS / 2, on=panel.face("top").move(y=PANEL_HEIGHT / 2 - NOTCH_DEPTH / 2 - 2.0))
s3d.hole(panel, MAIN_HOLE_DIAMETER, on=DIAGONAL_HOLE_POINTS)
s3d.hole(panel, CONNECTOR_HOLE_DIAMETER, on=s3d.grid(GRID_COLS, GRID_ROWS, GRID_SPACING, GRID_SPACING))