import sand3d as s3d

SPINE_LENGTH = 80.0
SPINE_WIDTH = 10.0
SPINE_HEIGHT = 8.0
FIN_HEIGHT = SPINE_LENGTH
FIN_BASE_WIDTH = SPINE_WIDTH
FIN_TOP_WIDTH = 40.0
FIN_DEPTH = 6.0
FIN_OUTWARD_OFFSET = 12.0
FIN_FILLET = 0.5
NUM_FINS = 8

spine = s3d.box("Spine", SPINE_WIDTH, SPINE_HEIGHT, SPINE_LENGTH)

def fin():
    start = s3d.at(s3d.rect(FIN_DEPTH, FIN_BASE_WIDTH), on=s3d.Frame((SPINE_WIDTH / 2, 0, SPINE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
    end = s3d.at(s3d.rect(FIN_DEPTH, FIN_TOP_WIDTH), on=s3d.Frame((SPINE_WIDTH / 2 + FIN_HEIGHT, FIN_OUTWARD_OFFSET, SPINE_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)))
    return s3d.loft("Fin", start, end)

fins = s3d.at(fin(), on=s3d.ring(NUM_FINS, 0))
s3d.join(spine, fins)