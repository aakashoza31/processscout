import sand3d as s3d

SEGMENT_WIDTH = 5
SEGMENT_COUNT = 4
PART_WIDTH = SEGMENT_WIDTH * SEGMENT_COUNT
PART_LENGTH = 20
EXTRUSION_OFFSET = 25

solid = s3d.extrude("SteppedSolid", s3d.poly([(0, 0), (PART_WIDTH, 0), (PART_WIDTH, 1), (15, 1), (15, 2), (10, 2), (10, 4), (5, 4), (5, 5), (0, 5)]), PART_LENGTH)
s3d.transform(solid, x=-PART_WIDTH / 2, y=PART_LENGTH / 2, rx=90)