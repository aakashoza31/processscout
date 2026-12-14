import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 2.0
RUNNER_TOTAL_HEIGHT = 100.0
SECTION_HEIGHT = 10.0
WIDTH_DECAY = 0.9
LENGTH_DECAY = 0.95
ROTATION_STEP = 5.0
FUEL_HOLE_DIAMETER = 8.0
FILLET_RADIUS = 0.5

length = BASE_LENGTH
width = BASE_WIDTH
sections = [s3d.at(s3d.rect(length, width), z=0), s3d.at(s3d.rect(length, width), z=BASE_THICKNESS)]
for i in range(int(RUNNER_TOTAL_HEIGHT / SECTION_HEIGHT)):
    length = length * LENGTH_DECAY
    width = width * WIDTH_DECAY
    sections.append(s3d.at(s3d.rect(length, width), z=BASE_THICKNESS + (i + 1) * SECTION_HEIGHT, rz=(i + 1) * ROTATION_STEP))
runner = s3d.loft("IntakeRunner", *sections)
s3d.hole(runner, FUEL_HOLE_DIAMETER, on=(0, 0))
s3d.fillet(runner, FILLET_RADIUS, edges="end")