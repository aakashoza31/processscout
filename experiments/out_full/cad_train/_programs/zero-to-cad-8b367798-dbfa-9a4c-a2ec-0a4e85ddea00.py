import sand3d as s3d

BEAM_LENGTH = 90.0
BEAM_WIDTH = 30.0
BEAM_HEIGHT = 10.0
GUSSET_LENGTH = 25.0
GUSSET_WIDTH = 15.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 15.0
CHAMFER_SIZE = 1.0

beam = s3d.box("beam", BEAM_LENGTH, BEAM_WIDTH, BEAM_HEIGHT)
beam = s3d.at(beam, x=-GUSSET_LENGTH / 2)
s3d.chamfer(beam, CHAMFER_SIZE, angle=30)
s3d.hole(beam, HOLE_DIAMETER, on=[s3d.Frame((-BEAM_LENGTH / 2 + HOLE_OFFSET - GUSSET_LENGTH / 2, 0, BEAM_HEIGHT / 2), normal=(0, 1, 0)), s3d.Frame((BEAM_LENGTH / 2 - HOLE_OFFSET - GUSSET_LENGTH / 2, 0, BEAM_HEIGHT / 2), normal=(0, 1, 0))])

def gusset(x):
    profile = s3d.poly([(0, 0), (GUSSET_LENGTH, 0), (0, GUSSET_WIDTH)])
    return s3d.extrude("gusset", profile, BEAM_HEIGHT, on=s3d.Frame((x, BEAM_WIDTH / 2, BEAM_HEIGHT / 2), normal=(0, -1, 0), up=(0, 0, 1)))

s3d.join(beam, gusset(-BEAM_LENGTH / 2 - GUSSET_LENGTH / 2), gusset(BEAM_LENGTH / 2 - GUSSET_LENGTH / 2))