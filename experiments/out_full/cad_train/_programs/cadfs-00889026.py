import sand3d as s3d

PLATE_WIDTH = 14
PLATE_HEIGHT = 288
PLATE_LENGTH = 3650
RELIEF_START = -PLATE_LENGTH / 2
RELIEF_END = 1270
RELIEF_BOTTOM = -PLATE_HEIGHT / 2
RELIEF_TOP = -27
HOLE_RADIUS = 12.5
HOLE_Y = 75
HOLE_POSITIONS = [-1406, -656, 94, 844]
CUT_DEPTH = PLATE_WIDTH + 2

part = s3d.box("Part", PLATE_WIDTH, PLATE_HEIGHT, PLATE_LENGTH)
relief_length = RELIEF_END - RELIEF_START
relief_center = (RELIEF_START + RELIEF_END) / 2
relief_height = RELIEF_TOP - RELIEF_BOTTOM
relief = s3d.at(s3d.box("Lower relief", CUT_DEPTH, relief_height, relief_length), y=(RELIEF_BOTTOM + RELIEF_TOP) / 2, z=relief_center)
s3d.cut(part, relief)
holes = s3d.at(s3d.cylinder("Hole cutters", HOLE_RADIUS * 2, CUT_DEPTH), x=0, y=HOLE_Y, z=0, ry=90)
s3d.cut(part, s3d.at(holes, on=[s3d.Frame((0, 0, z)) for z in HOLE_POSITIONS]))