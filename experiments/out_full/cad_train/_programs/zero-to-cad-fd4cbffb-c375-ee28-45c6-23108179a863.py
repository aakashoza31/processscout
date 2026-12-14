import sand3d as s3d

BASE_RADIUS = 30.0
BASE_HEIGHT = 10.0
PROFILE_CHAMFER = 1.0
PLATFORM_LENGTH = 40.0
PLATFORM_WIDTH = 30.0
PLATFORM_HEIGHT = 8.0
HOLE_DIAMETER = 4.6
HOLE_PITCH_X = 20.0
HOLE_PITCH_Y = 15.0
GRID_ROWS = 2
GRID_COLS = 4
CHAMFER_TOP = 0.8

base_profile = s3d.poly([(0, 0), (BASE_RADIUS - PROFILE_CHAMFER, 0), (BASE_RADIUS, PROFILE_CHAMFER), (BASE_RADIUS, BASE_HEIGHT - 2), s3d.arc(center=(BASE_RADIUS - 2, BASE_HEIGHT - 2), r=2, start=0, end=135), (0, BASE_HEIGHT)])
base = s3d.revolve("base", base_profile)
platform = s3d.extrude("platform", s3d.rect(PLATFORM_LENGTH, PLATFORM_WIDTH, chamfer=CHAMFER_TOP), PLATFORM_HEIGHT, on=s3d.Frame((0, 0, BASE_HEIGHT)))
base = s3d.join(base, platform)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(GRID_COLS, GRID_ROWS, HOLE_PITCH_X, HOLE_PITCH_Y))