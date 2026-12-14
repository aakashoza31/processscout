import sand3d as s3d

TAB_THICKNESS = 5.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 10.0
FILLET_RADIUS = 1.0

tab = s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_HEIGHT)
s3d.fillet(tab, FILLET_RADIUS, edges="top")