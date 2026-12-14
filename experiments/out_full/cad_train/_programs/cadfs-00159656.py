import sand3d as s3d

OUTER_HALF_WIDTH = 96.44
OUTER_HALF_HEIGHT = 55.37
OUTER_CORNER_RADIUS = 12.7
BASE_THICKNESS = 0.762
PANEL_LEFT = -84.75
PANEL_RIGHT = 81.54
PANEL_BOTTOM = -52.03
PANEL_TOP = 48.77
PANEL_THICKNESS = 5.08
PAD_WIDTH = 14.477
PAD_HEIGHT = 7.874
PAD_DEPTH = 2.413
PAD_CHAMFER = 1.27
BRIDGE_LEFT = -20.07
BRIDGE_RIGHT = 19.93
BRIDGE_HEIGHT = 5.08

# Measured pad centre coordinates from the source sketch, rounded to 0.01 mm.
PAD_CENTRES = [(-63.99, 33.78), (-63.99, -31.88), (62.22, 33.78), (62.22, -31.88), (-37.27, 28.95), (-37.27, -19.31), (19.11, 28.95), (19.11, -19.31)]

def raised_pad(x, y):
    return s3d.at(s3d.extrude("raised pad", s3d.rect(PAD_WIDTH, PAD_HEIGHT, r=PAD_CHAMFER), PAD_DEPTH), x=x, y=y, z=BASE_THICKNESS + PANEL_THICKNESS)

base = s3d.extrude("main plate", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT, r=OUTER_CORNER_RADIUS), BASE_THICKNESS)
raised = s3d.at(s3d.extrude("inset raised panel", s3d.rect(PANEL_RIGHT - PANEL_LEFT, PANEL_TOP - PANEL_BOTTOM, r=1.0), PANEL_THICKNESS), x=(PANEL_LEFT + PANEL_RIGHT) / 2, y=(PANEL_BOTTOM + PANEL_TOP) / 2, z=BASE_THICKNESS)
bridge = s3d.at(s3d.extrude("central reinforcing bridge", s3d.rect(BRIDGE_RIGHT - BRIDGE_LEFT, BRIDGE_HEIGHT, r=0.8), BRIDGE_HEIGHT), x=(BRIDGE_LEFT + BRIDGE_RIGHT) / 2, z=BASE_THICKNESS)
s3d.join(raised, bridge)
pads = [raised_pad(x, y) for x, y in PAD_CENTRES]
s3d.join(raised, pads)