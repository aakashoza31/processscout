import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 60.0
FLANGE_HALF_WIDTH = 15.0
FLANGE_THICKNESS = 8.0
WEB_THICKNESS = 5.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_SPACING = 30.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 4.0

beam = s3d.extrude("I_beam", s3d.poly([
    (-FLANGE_HALF_WIDTH, -BEAM_HEIGHT / 2),
    (FLANGE_HALF_WIDTH, -BEAM_HEIGHT / 2),
    (FLANGE_HALF_WIDTH, -BEAM_HEIGHT / 2 + FLANGE_THICKNESS),
    (WEB_THICKNESS / 2, -BEAM_HEIGHT / 2 + FLANGE_THICKNESS),
    (WEB_THICKNESS / 2, BEAM_HEIGHT / 2 - FLANGE_THICKNESS),
    (FLANGE_HALF_WIDTH, BEAM_HEIGHT / 2 - FLANGE_THICKNESS),
    (FLANGE_HALF_WIDTH, BEAM_HEIGHT / 2),
    (-FLANGE_HALF_WIDTH, BEAM_HEIGHT / 2),
    (-FLANGE_HALF_WIDTH, BEAM_HEIGHT / 2 - FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, BEAM_HEIGHT / 2 - FLANGE_THICKNESS),
    (-WEB_THICKNESS / 2, -BEAM_HEIGHT / 2 + FLANGE_THICKNESS),
    (-FLANGE_HALF_WIDTH, -BEAM_HEIGHT / 2 + FLANGE_THICKNESS),
]), BEAM_LENGTH)
s3d.fillet(beam, FILLET_RADIUS, edges="side")

flange_center_offset = BEAM_HEIGHT / 2 - FLANGE_THICKNESS / 2
hole_frames = [
    s3d.Frame((0, -flange_center_offset, BEAM_LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, -flange_center_offset, BEAM_LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, flange_center_offset, BEAM_LENGTH / 2 - HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, flange_center_offset, BEAM_LENGTH / 2 + HOLE_SPACING / 2), normal=(1, 0, 0), up=(0, 0, 1)),
]
s3d.hole(beam, HOLE_DIAMETER, depth=FLANGE_HALF_WIDTH * 2 + FILLET_RADIUS * 2, on=hole_frames)
