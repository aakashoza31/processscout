import sand3d as s3d

SPACER_WIDTH = 40.0
SPACER_LENGTH = 30.0
SPACER_THICKNESS = 5.0
NOTCH_WIDTH = 8.0
NOTCH_DEPTH = 5.0
BORE_DIAMETER = 10.0
TAB_WIDTH = 6.0
TAB_LENGTH = 12.0
TAB_THICKNESS = 2.0
TAB_CHAMFER = 0.8
EDGE_CHAMFER = 0.5

base = s3d.box("Spacer", SPACER_WIDTH, SPACER_LENGTH, SPACER_THICKNESS)
notch = s3d.at(s3d.box("Edge extension", NOTCH_WIDTH, NOTCH_DEPTH, SPACER_THICKNESS), x=SPACER_WIDTH / 2 - NOTCH_WIDTH / 2)
s3d.join(base, notch)
# Tabs are centred at the four cardinal positions and rotate with each frame.
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), z=SPACER_THICKNESS)
tabs = s3d.at(tab, on=s3d.ring(4, SPACER_WIDTH / 2 - TAB_WIDTH / 2))
s3d.join(base, tabs)
s3d.hole(base, BORE_DIAMETER)
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom", angle=30)
