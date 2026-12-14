import sand3d as s3d

JAW_LENGTH = 70.0
JAW_WIDTH = 30.0
JAW_THICKNESS = 12.0
INNER_GAP_DEPTH = 4.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 8.0
RIB_SPACING = 12.0
HOLE_DIAMETER = 4.0
HOLE_SPACING_X = 15.0
HOLE_SPACING_Y = 12.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
BLIND_HOLE_DEPTH = 6.0
CHAMFER_DISTANCE = 0.5

pocket_profile = s3d.rect(JAW_LENGTH - 20, JAW_WIDTH - 20)
rib_width = JAW_WIDTH - 2 * RIB_SPACING
num_ribs = int(JAW_LENGTH // RIB_SPACING)
base = s3d.box("base", JAW_LENGTH, JAW_WIDTH, JAW_THICKNESS)
s3d.pocket(base, pocket_profile, depth=INNER_GAP_DEPTH, on=base.face("top"))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, rib_width, RIB_HEIGHT), on=s3d.grid(num_ribs, 1, RIB_SPACING).move(x=-JAW_LENGTH / 2 + RIB_THICKNESS / 2 + (num_ribs - 1) * RIB_SPACING / 2, z=JAW_THICKNESS - RIB_HEIGHT))
s3d.join(base, ribs)
hole_frames = s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=-JAW_LENGTH / 2 + HOLE_SPACING_X + (HOLE_COLUMNS - 1) * HOLE_SPACING_X / 2, y=-JAW_WIDTH / 2 + HOLE_SPACING_Y + (HOLE_ROWS - 1) * HOLE_SPACING_Y / 2)
s3d.hole(base, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=hole_frames.move(z=JAW_THICKNESS))