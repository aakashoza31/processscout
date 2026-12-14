import sand3d as s3d

BASE_RADIUS = 20.0
BASE_HEIGHT = 30.0
STEP_RADIUS = 30.0
STEP_HEIGHT = 20.0
TOOTH_WIDTH = 4.0
TOOTH_HEIGHT = 6.0
GEAR_TOOTH_HEIGHT = 5.0
GEAR_TOOTH_COUNT = 12
THREAD_PITCH = 8.0
THREAD_DEPTH = 3.0
THREAD_WIDTH = 5.0
THREAD_LENGTH = STEP_HEIGHT
CHAMFER_DIST = 0.8

shaft = s3d.cylinder("Stepped shaft", BASE_RADIUS * 2, BASE_HEIGHT)
step = s3d.at(s3d.cylinder("Step", STEP_RADIUS * 2, STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(shaft, step)
tooth = s3d.at(s3d.box("Gear tooth", TOOTH_WIDTH, TOOTH_HEIGHT, GEAR_TOOTH_HEIGHT), z=BASE_HEIGHT + STEP_HEIGHT / 2 + GEAR_TOOTH_HEIGHT / 2)
teeth = s3d.at(tooth, on=s3d.ring(GEAR_TOOTH_COUNT, STEP_RADIUS))
s3d.join(shaft, teeth)
s3d.chamfer(shaft, CHAMFER_DIST, angle=1)
