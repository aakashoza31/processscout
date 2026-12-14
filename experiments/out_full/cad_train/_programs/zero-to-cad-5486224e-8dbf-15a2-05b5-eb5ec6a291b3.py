import sand3d as s3d
import math

PAD_LENGTH = 80.0
PAD_WIDTH = 60.0
PAD_THICKNESS = 5.0
LOFT_STEPS = 5
STEP_HEIGHT = 8.0
SIZE_DECREMENT = 5.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 12.0
CHAMFER_DISTANCE = 1.0
BOLT_HOLE_DIAMETER = 4.0
BOLT_MARGIN = 8.0
BOLT_SPACING_X = 20.0
BOLT_SPACING_Y = 20.0
BOLT_ROWS = 2
BOLT_COLS = 2

TOP_Z = LOFT_STEPS * STEP_HEIGHT
TAPER_ANGLE = math.degrees(math.atan((LOFT_STEPS * SIZE_DECREMENT / 2) / TOP_Z))
body = s3d.extrude("EngineMountPad", s3d.rect(PAD_LENGTH, PAD_WIDTH), TOP_Z, taper=TAPER_ANGLE)
boss = s3d.at(s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT), z=TOP_Z)
s3d.join(body, boss)
s3d.chamfer(body, CHAMFER_DISTANCE, angle=1.0)
x_start = -PAD_LENGTH / 2 + BOLT_MARGIN
y_start = -PAD_WIDTH / 2 + BOLT_MARGIN
pattern_x = x_start + (BOLT_COLS - 1) * BOLT_SPACING_X / 2
pattern_y = y_start + (BOLT_ROWS - 1) * BOLT_SPACING_Y / 2
s3d.hole(body, BOLT_HOLE_DIAMETER, depth=TOP_Z + BOSS_HEIGHT + PAD_THICKNESS, on=s3d.grid(BOLT_COLS, BOLT_ROWS, BOLT_SPACING_X, BOLT_SPACING_Y).move(x=pattern_x, y=pattern_y))