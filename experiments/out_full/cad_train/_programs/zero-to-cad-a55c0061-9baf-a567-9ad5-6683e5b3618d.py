import sand3d as s3d

PANEL_WIDTH = 80.0
PANEL_HEIGHT = 60.0
PANEL_THICKNESS = 5.0
RIM_FILLET = 2.0
TAB_CHAMFER = 0.5

panel = s3d.box("AudioJackPanel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.fillet(panel, RIM_FILLET, edges="top")
s3d.chamfer(panel, TAB_CHAMFER, edges="bottom")