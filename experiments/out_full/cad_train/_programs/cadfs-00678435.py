import sand3d as s3d

X_LEFT = -110.72
X_RIGHT = 105.18
BEAM_LENGTH = X_RIGHT - X_LEFT
BEAM_WIDTH = 44.45
BEAM_HEIGHT = 76.2
WALL_THICKNESS = 5.08
END_BAND_WIDTH = 12.7
LEG_WIDTH = 6.35
LEG_HEIGHT = 50.8
LEG_INSET = 6.35
HOLE_DIAMETER = 12.0
HOLE_Y = -6.731
HOLE_SPACING = 34.925
HOLE_COUNT = 5
HOLE_FIRST_X = 67.08
NOTCH_DEPTH = 1.905
NOTCH_HEIGHT = 6.35

beam = s3d.box("beam", BEAM_LENGTH, BEAM_WIDTH, BEAM_HEIGHT)
inner_length = BEAM_LENGTH - 2 * WALL_THICKNESS
inner_width = BEAM_WIDTH - 2 * WALL_THICKNESS
cavity_height = BEAM_HEIGHT - WALL_THICKNESS
cavity = s3d.at(s3d.box("underside cavity", inner_length, inner_width, cavity_height), z=0)
s3d.cut(beam, cavity)

band_offset = BEAM_LENGTH / 2 + END_BAND_WIDTH / 2
bands = s3d.at(s3d.box("end band", END_BAND_WIDTH, BEAM_WIDTH, BEAM_HEIGHT), on=[s3d.Frame((-band_offset, 0, 0)), s3d.Frame((band_offset, 0, 0))])
s3d.join(beam, bands)

foot_offset = BEAM_LENGTH / 2
foot_y = BEAM_WIDTH / 2 - LEG_WIDTH / 2
feet = s3d.at(s3d.box("end foot", END_BAND_WIDTH, LEG_WIDTH, LEG_HEIGHT), on=[s3d.Frame((-foot_offset, -foot_y, 0)), s3d.Frame((-foot_offset, foot_y, 0)), s3d.Frame((foot_offset, -foot_y, 0)), s3d.Frame((foot_offset, foot_y, 0))])
s3d.join(beam, feet)

hole_frames = s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=HOLE_FIRST_X - (HOLE_COUNT - 1) * HOLE_SPACING / 2, y=HOLE_Y, z=BEAM_HEIGHT - WALL_THICKNESS)
s3d.hole(beam, HOLE_DIAMETER, depth=WALL_THICKNESS, on=hole_frames)

relief_offset = BEAM_LENGTH / 2 - WALL_THICKNESS
reliefs = s3d.at(s3d.box("end relief", NOTCH_DEPTH, BEAM_WIDTH, NOTCH_HEIGHT), on=[s3d.Frame((-relief_offset, 0, BEAM_HEIGHT - NOTCH_HEIGHT)), s3d.Frame((relief_offset, 0, BEAM_HEIGHT - NOTCH_HEIGHT))])
s3d.cut(beam, reliefs)