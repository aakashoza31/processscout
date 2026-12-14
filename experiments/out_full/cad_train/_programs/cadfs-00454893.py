import sand3d as s3d

BEAM_WIDTH = 50
BEAM_HEIGHT = 100
BEAM_LENGTH = 800
NOTCH_RADIUS = 20
NOTCH_DEPTH = 25
NOTCH_END_OFFSET = 65
NOTCH_COUNT = 2

beam = s3d.box("Beam", BEAM_WIDTH, BEAM_LENGTH, BEAM_HEIGHT)
cutter = s3d.cylinder("Notch cutter", NOTCH_RADIUS * 2, NOTCH_DEPTH)
frames = s3d.grid(1, NOTCH_COUNT, 0, BEAM_LENGTH - 2 * NOTCH_END_OFFSET).move(x=0, z=BEAM_HEIGHT)
cutters = s3d.at(cutter, on=frames, ry=90)
s3d.cut(beam, cutters)