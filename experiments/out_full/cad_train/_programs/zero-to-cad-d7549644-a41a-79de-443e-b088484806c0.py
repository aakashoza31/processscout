import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
TOP_FILLET_RADIUS = 4.0
WALL_THICKNESS = 2.0
BASE_FILLET_RADIUS = 3.0
TOP_CHAMFER_DISTANCE = 0.5
VENT_HOLE_DIAMETER = 5.0
VENT_HOLE_SPACING = 8.0
VENT_HOLE_ROWS = 3
VENT_HOLE_COLS = 5

profile_rect_height = CHUTE_HEIGHT - TOP_FILLET_RADIUS
profile_circle_radius = CHUTE_WIDTH / 2
inner_width = CHUTE_WIDTH - 2 * WALL_THICKNESS
inner_rect_height = profile_rect_height - 2 * WALL_THICKNESS
inner_circle_radius = profile_circle_radius - WALL_THICKNESS
inner_length = CHUTE_LENGTH - 2 * WALL_THICKNESS
profile_y = (profile_rect_height + 2 * profile_circle_radius) / 2

chute = s3d.at(s3d.box("Chute", CHUTE_WIDTH, profile_rect_height, CHUTE_LENGTH), y=-profile_y)
lobe = s3d.at(s3d.cylinder("Outer profile lobe", 2 * profile_circle_radius, CHUTE_LENGTH), y=profile_rect_height - profile_y)
s3d.join(chute, lobe)

cavity = s3d.at(s3d.box("Inner cavity", inner_width, inner_rect_height, inner_length), y=-profile_y, z=WALL_THICKNESS)
inner_lobe = s3d.at(s3d.cylinder("Inner cavity lobe", 2 * inner_circle_radius, inner_length), y=profile_rect_height - profile_y, z=WALL_THICKNESS)
s3d.join(cavity, inner_lobe)
s3d.cut(chute, cavity)

vent_plane = s3d.Frame((0, -CHUTE_WIDTH / 2 - profile_y, WALL_THICKNESS + 2.0 + (VENT_HOLE_ROWS - 1) * VENT_HOLE_SPACING / 2), normal=(0, -1, 0), up=(0, 0, 1))
vent_frames = s3d.grid(VENT_HOLE_COLS, VENT_HOLE_ROWS, VENT_HOLE_SPACING, VENT_HOLE_SPACING, on=vent_plane)
s3d.hole(chute, VENT_HOLE_DIAMETER, on=vent_frames)
