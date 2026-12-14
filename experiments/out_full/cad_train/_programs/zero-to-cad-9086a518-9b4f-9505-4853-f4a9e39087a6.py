import sand3d as s3d

CYL_DIAMETER = 50.0
CYL_LENGTH = 80.0
NOTCH_WIDTH = 12.0
NOTCH_HEIGHT = 10.0
NOTCH_DEPTH = 40.0
HELIX_RADIUS = 20.0
HELIX_PITCH = 10.0
HELIX_TURNS = 4
CHANNEL_RADIUS = 4.0
CHAMFER_DISTANCE = 2.0

base = s3d.cylinder("Parametric part", CYL_DIAMETER, CYL_LENGTH)
notch = s3d.rect(NOTCH_WIDTH, NOTCH_HEIGHT)
s3d.pocket(base, notch, depth=NOTCH_DEPTH, on=base.face("top"))
channel_path = s3d.helix(HELIX_RADIUS * 2, HELIX_PITCH, HELIX_PITCH * HELIX_TURNS)
channel = s3d.sweep("Helical channel cutter", s3d.circle(CHANNEL_RADIUS * 2), channel_path)
s3d.cut(base, channel)
s3d.chamfer(base, CHAMFER_DISTANCE, edges="top")