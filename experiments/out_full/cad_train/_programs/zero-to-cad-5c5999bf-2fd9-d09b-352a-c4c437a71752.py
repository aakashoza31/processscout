import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 40.0
OUTER_THICKNESS = 2.0
INNER_THICKNESS = 1.5
GAP_BETWEEN_WALLS = 2.0
VENT_DIAMETER = 4.0
VENT_COLS = 6
VENT_ROWS = 4
CHAMFER_DISTANCE = 0.5

outer = s3d.box("outer wall", CHUTE_LENGTH, CHUTE_WIDTH, CHUTE_HEIGHT)
s3d.pocket(outer, s3d.rect(CHUTE_LENGTH - 2 * OUTER_THICKNESS, CHUTE_WIDTH - 2 * OUTER_THICKNESS), CHUTE_HEIGHT - OUTER_THICKNESS, on=outer.face("top"))
inner_length = CHUTE_LENGTH - 2 * OUTER_THICKNESS - 2 * GAP_BETWEEN_WALLS
inner_width = CHUTE_WIDTH - 2 * OUTER_THICKNESS - 2 * GAP_BETWEEN_WALLS
inner_height = CHUTE_HEIGHT - OUTER_THICKNESS
inner = s3d.box("inner wall", inner_length, inner_width, inner_height)
s3d.pocket(inner, s3d.rect(inner_length - 2 * INNER_THICKNESS, inner_width - 2 * INNER_THICKNESS), inner_height - INNER_THICKNESS, on=inner.face("top"))
s3d.join(outer, inner)
vent_pitch_x = (CHUTE_WIDTH - 2 * OUTER_THICKNESS - 2 * GAP_BETWEEN_WALLS - VENT_DIAMETER) / (VENT_COLS - 1)
vent_pitch_z = (CHUTE_HEIGHT - OUTER_THICKNESS - VENT_DIAMETER) / (VENT_ROWS - 1)
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, vent_pitch_x, vent_pitch_z).move(z=CHUTE_HEIGHT / 2).turn(rx=90).move(y=CHUTE_WIDTH / 2)
s3d.hole(outer, VENT_DIAMETER, depth=CHUTE_WIDTH + 2 * (OUTER_THICKNESS + GAP_BETWEEN_WALLS), on=vent_frames)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=60)