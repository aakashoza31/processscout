import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 40.0
FLANGE_WIDTH = 30.0
FLANGE_THICKNESS = 8.0
FILLET_RADIUS = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0

WIDTH = FLANGE_WIDTH * 2
HALF_HEIGHT = BEAM_HEIGHT / 2
T = FLANGE_THICKNESS

profile = s3d.poly([
    (-WIDTH / 2, BEAM_HEIGHT),
    ( WIDTH / 2, BEAM_HEIGHT),
    ( WIDTH / 2, BEAM_HEIGHT - T),
    ( T / 2, BEAM_HEIGHT - T),
    ( T / 2, T),
    ( WIDTH / 2, T),
    ( WIDTH / 2, 0),
    (-WIDTH / 2, 0),
    (-WIDTH / 2, T),
    (-T / 2, T),
    (-T / 2, BEAM_HEIGHT - T),
    (-WIDTH / 2, BEAM_HEIGHT - T),
], fillet=FILLET_RADIUS)
beam = s3d.extrude("I_beam", profile, BEAM_LENGTH)
beam = s3d.at(beam, y=BEAM_LENGTH / 2, rx=90)
