import sand3d as s3d

BASE_WIDTH = 80.0
BASE_LENGTH = 80.0
BASE_THICKNESS = 5.0
DOME_HEIGHT = 40.0
STEPS = 8
RADIUS_START = 30.0
MIN_RADIUS = 2.0

sections = [s3d.at(s3d.rect(BASE_WIDTH, BASE_LENGTH), z=0), s3d.at(s3d.circle(2 * RADIUS_START), z=BASE_THICKNESS)]
for level in range(1, STEPS + 1):
    radius = max(RADIUS_START * (1 - level / STEPS), MIN_RADIUS)
    sections.append(s3d.at(s3d.circle(2 * radius), z=BASE_THICKNESS + DOME_HEIGHT * level / STEPS))
s3d.loft("lofted_dome", *sections)