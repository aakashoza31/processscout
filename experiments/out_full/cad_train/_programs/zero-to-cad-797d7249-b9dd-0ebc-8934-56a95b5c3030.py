import sand3d as s3d

BEAM_LENGTH = 100.0
WEB_HEIGHT = 50.0
FLANGE_WIDTH = 80.0
WEB_THICKNESS = 5.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 8.0

profile = s3d.poly([
    (0, -WEB_HEIGHT / 2 - WEB_THICKNESS),
    (FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 - WEB_THICKNESS),
    (FLANGE_WIDTH / 2, -WEB_HEIGHT / 2),
    (WEB_THICKNESS, -WEB_HEIGHT / 2),
    (WEB_THICKNESS, WEB_HEIGHT / 2),
    (FLANGE_WIDTH / 2, WEB_HEIGHT / 2),
    (FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + WEB_THICKNESS),
    (0, WEB_HEIGHT / 2 + WEB_THICKNESS),
    (-FLANGE_WIDTH / 2, WEB_HEIGHT / 2 + WEB_THICKNESS),
    (-FLANGE_WIDTH / 2, WEB_HEIGHT / 2),
    (-WEB_THICKNESS, WEB_HEIGHT / 2),
    (-WEB_THICKNESS, -WEB_HEIGHT / 2),
    (-FLANGE_WIDTH / 2, -WEB_HEIGHT / 2),
    (-FLANGE_WIDTH / 2, -WEB_HEIGHT / 2 - WEB_THICKNESS),
], chamfer=CHAMFER_SIZE)
beam = s3d.extrude("Beam", profile, BEAM_LENGTH, on=s3d.Frame((0, 50, 30), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(beam, HOLE_DIAMETER, on=s3d.Frame((40, 0, 30), normal=(1, 0, 0), up=(0, 1, 0)))