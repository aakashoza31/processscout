import sand3d as s3d

PART_WIDTH = 100
PART_HEIGHT = 100
INITIAL_EXTRUDE_DEPTH = 100
INITIAL_OFFSET = 25
CUT_WIDTH = 100
CUT_HEIGHT = 80
CUT_DEPTH = 40
CUT_OFFSET = 25

part = s3d.extrude("ParametricSolid", s3d.poly([(-50, -50), (50, -50), (50, 50), (30, 50), (30, -15), (-50, -15)]), PART_WIDTH, both=True)
part = s3d.at(part, z=50, rx=90, rz=90)