import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
TOTAL_HEIGHT = 100.0
SECTION_COUNT = 9
SECTION_HEIGHT = TOTAL_HEIGHT / SECTION_COUNT
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 10.0
SIDE_HOLE_DIAMETER = 5.0
HOLE_SPACING = 15.0

part = s3d.loft("LoftedSolid",
    s3d.at(s3d.rect(BASE_LENGTH, BASE_WIDTH), z=0),
    s3d.at(s3d.rect(BASE_LENGTH * 8 / 9, BASE_WIDTH * 8 / 9), z=SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 7 / 9, BASE_WIDTH * 7 / 9), z=2 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 6 / 9, BASE_WIDTH * 6 / 9), z=3 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 5 / 9, BASE_WIDTH * 5 / 9), z=4 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 4 / 9, BASE_WIDTH * 4 / 9), z=5 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 3 / 9, BASE_WIDTH * 3 / 9), z=6 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH * 2 / 9, BASE_WIDTH * 2 / 9), z=7 * SECTION_HEIGHT),
    s3d.at(s3d.rect(BASE_LENGTH / 9, BASE_WIDTH / 9), z=8 * SECTION_HEIGHT),
    s3d.at(s3d.rect(1.0, 1.0), z=TOTAL_HEIGHT))
s3d.hole(part, HOLE_DIAMETER)
s3d.hole(part, SIDE_HOLE_DIAMETER, on=[s3d.Frame((0, 0, 10), normal=(0, 1, 0)), s3d.Frame((0, 0, 25), normal=(0, 1, 0)), s3d.Frame((0, 0, 40), normal=(0, 1, 0)), s3d.Frame((0, 0, 55), normal=(0, 1, 0)), s3d.Frame((0, 0, 70), normal=(0, 1, 0)), s3d.Frame((0, 0, 85), normal=(0, 1, 0)), s3d.Frame((0, 0, 100), normal=(0, 1, 0))])