import sand3d as s3d

CHANNEL_TOTAL_WIDTH = 80.0
CHANNEL_TOTAL_HEIGHT = 50.0
FLANGE_THICKNESS = 12.0
WEB_STEP_HEIGHT = 20.0
WEB_STEP_EXTRA = 5.0
CHANNEL_DEPTH = 40.0
FILLET_RADIUS = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
HOLE_OFFSET_Y = 8.0
CHAMFER_DISTANCE = 1.0

inner_width = CHANNEL_TOTAL_WIDTH - 2 * FLANGE_THICKNESS
inner_height = CHANNEL_TOTAL_HEIGHT - 2 * FLANGE_THICKNESS
step_center_y = -inner_height / 2 + WEB_STEP_HEIGHT / 2
slot_bottom_y = step_center_y + WEB_STEP_HEIGHT / 2
slot_top_y = inner_height / 2
half_width = CHANNEL_TOTAL_WIDTH / 2
half_height = CHANNEL_TOTAL_HEIGHT / 2
profile = s3d.poly([
    (-half_width + CHAMFER_DISTANCE, -half_height),
    (half_width - CHAMFER_DISTANCE, -half_height),
    (half_width, -half_height + CHAMFER_DISTANCE),
    (half_width, half_height - FILLET_RADIUS),
    s3d.arc(center=(half_width - FILLET_RADIUS, half_height - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (-half_width + FILLET_RADIUS, half_height),
    s3d.arc(center=(-half_width + FILLET_RADIUS, half_height - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (-half_width, -half_height + CHAMFER_DISTANCE),
])
body = s3d.extrude("Channel", profile, CHANNEL_DEPTH)
s3d.pocket(body, s3d.rect(inner_width, slot_top_y - slot_bottom_y), depth=CHANNEL_DEPTH, on=s3d.Frame((0, (slot_bottom_y + slot_top_y) / 2, CHANNEL_DEPTH)))
s3d.hole(body, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=0, z=HOLE_OFFSET_Y).turn(rx=90))