import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
ARRAY_RADIUS = 5
ARRAY_COUNT = 6
ARRAY_START_ANGLE = 0
ARRAY_ANGLE = 360
RECT_WIDTH = 2
RECT_HEIGHT = 1
CUT_DEPTH = 5

base = s3d.box("Base", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
cutter_height = CUT_DEPTH + BOX_HEIGHT / 100
tool = s3d.at(s3d.box("Cutter", RECT_WIDTH, RECT_HEIGHT, cutter_height), z=BOX_HEIGHT - CUT_DEPTH)
cutters = s3d.at(tool, on=s3d.ring(ARRAY_COUNT, ARRAY_RADIUS, start=ARRAY_START_ANGLE, angle=ARRAY_ANGLE))
base = s3d.cut(base, cutters)