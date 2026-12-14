import sand3d as s3d

HALF_WIDTH = 775
HALF_LENGTH = 1250
BASE_OFFSET = 25.4
EXTRUSION_DEPTH = 1900
CUT_DEPTH = 25.4
CUT_LOWER_HEIGHT = 1066.8

block = s3d.at(s3d.box("FeatureSolid", 2 * HALF_WIDTH, 2 * HALF_LENGTH, EXTRUSION_DEPTH), z=BASE_OFFSET)
cut_profile = s3d.poly([(-HALF_LENGTH, CUT_LOWER_HEIGHT), (-HALF_LENGTH, EXTRUSION_DEPTH - CUT_DEPTH), (HALF_LENGTH, EXTRUSION_DEPTH - CUT_DEPTH)])
cut_frame = s3d.Frame((-HALF_WIDTH, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
cutter = s3d.extrude("TriangularCut", cut_profile, 2 * HALF_WIDTH, on=cut_frame)
s3d.cut(block, cutter)