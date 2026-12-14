import sand3d as s3d

PANEL_WIDTH = 80
PANEL_HEIGHT = 60
PANEL_THICKNESS = 4
CHAMFER_DIST = 0.8
RIB_WIDTH = 10
RIB_HEIGHT = 30
RIB_DEPTH = 1.5
NUM_TAPS = 6
TAP_SPACING = 12
TAP_START_X = -20
TAP_Y = -15
TAP_DIAMETER = 3
TAP_DEPTH = 2.5

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
s3d.chamfer(panel, CHAMFER_DIST)
s3d.pocket(panel, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH, on=panel.face("top"))
hole_frames = s3d.grid(NUM_TAPS, 1, TAP_SPACING, on=panel.face("top")).move(x=TAP_START_X + (NUM_TAPS - 1) * TAP_SPACING / 2, y=TAP_Y)
s3d.hole(panel, TAP_DIAMETER, depth=TAP_DEPTH, on=hole_frames)