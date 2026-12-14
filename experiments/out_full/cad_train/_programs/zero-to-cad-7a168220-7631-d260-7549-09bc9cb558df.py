import sand3d as s3d

HEX_SIDE = 30
KNOB_HEIGHT = 25
CAVITY_RADIUS = 8
SLOT_WIDTH = 5
SLOT_LENGTH = 20
SLOT_DEPTH = 2
CHAMFER_DIST = 1.0
HEX_RADIUS = HEX_SIDE

base = s3d.extrude("knob", s3d.polygon(6, HEX_RADIUS), KNOB_HEIGHT)
s3d.chamfer(base, CHAMFER_DIST, edges="side")
s3d.hole(base, 2 * CAVITY_RADIUS)