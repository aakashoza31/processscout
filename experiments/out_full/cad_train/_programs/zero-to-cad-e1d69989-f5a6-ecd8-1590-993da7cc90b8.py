import sand3d as s3d

RESERVOIR_TOTAL_HEIGHT = 60.0
BASE_THICKNESS = 0.1
STEP_COUNT = 6
START_RADIUS = 30.0
PLATE_WIDTH = 50.0
PLATE_LENGTH = 70.0
RIM_FILLET_RADIUS = 2.0
MOUNT_HOLE_DIAMETER = 5.0
RIB_WIDTH = 8.0
RIB_LENGTH = 20.0
RIB_HEIGHT = 5.0

step_height = (RESERVOIR_TOTAL_HEIGHT - BASE_THICKNESS) / STEP_COUNT
result = s3d.cylinder("base", START_RADIUS * 2, BASE_THICKNESS)
for i in range(1, STEP_COUNT + 1):
    t = i / STEP_COUNT
    radius_i = START_RADIUS * (1 - 0.5 * t)
    width_i = PLATE_WIDTH * t
    length_i = PLATE_LENGTH * t
    z_bottom = BASE_THICKNESS + (i - 1) * step_height
    z_top = BASE_THICKNESS + i * step_height
    segment = s3d.loft("loft_step", s3d.at(s3d.circle(radius_i * 2), z=z_bottom), s3d.at(s3d.rect(width_i, length_i), z=z_top))
    result = s3d.join(result, segment)
rib1 = s3d.at(s3d.box("rib1", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=-PLATE_WIDTH / 4, y=-PLATE_LENGTH / 4)
rib2 = s3d.at(s3d.box("rib2", RIB_WIDTH, RIB_LENGTH, RIB_HEIGHT), x=PLATE_WIDTH / 4, y=PLATE_LENGTH / 4)
result = s3d.join(result, rib1, rib2)
s3d.hole(result, MOUNT_HOLE_DIAMETER)
