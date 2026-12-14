import sand3d as s3d

FRAME_LENGTH = 80.0
FRAME_WIDTH = 40.0
FRAME_THICKNESS = 10.0
GUSSET_HEIGHT = 20.0
GUSSET_THICKNESS = FRAME_THICKNESS

base = s3d.box("Base", FRAME_LENGTH, FRAME_WIDTH, FRAME_THICKNESS)
base = s3d.at(base, x=-GUSSET_THICKNESS / 2)
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (0, GUSSET_HEIGHT), (GUSSET_THICKNESS, 0)]), GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=FRAME_LENGTH / 2 - GUSSET_THICKNESS / 2, rx=90, rz=90)
s3d.join(base, gusset)