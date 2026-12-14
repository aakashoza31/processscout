import sand3d as s3d

BEAM_LENGTH = 80.0
FLANGE_WIDTH = 30.0
WEB_HEIGHT = 60.0
FLANGE_THICKNESS = 8.0
WEB_THICKNESS = 6.0
FILLET_RADIUS = 2.0

profile = s3d.poly([(-3, -30), (3, -30), (3, 22), (33, 22), (33, 30), (3, 30), (-3, 30), (-33, 30), (-33, 22), (-3, 22)], fillet=FILLET_RADIUS)
beam = s3d.extrude("Beam", profile, BEAM_LENGTH)