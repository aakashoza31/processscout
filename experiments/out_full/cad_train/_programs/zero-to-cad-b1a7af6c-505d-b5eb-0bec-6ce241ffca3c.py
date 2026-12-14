import sand3d as s3d

PANEL_WIDTH = 100.0
PANEL_HEIGHT = 30.0
PANEL_THICKNESS = 5.0
CHAMFER_SIZE = 1.0

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_SIZE, edges="all", angle=30.0)