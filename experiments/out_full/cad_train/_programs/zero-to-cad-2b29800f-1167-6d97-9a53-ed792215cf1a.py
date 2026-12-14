import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 6.0
CHAMFER_SIZE = 1.0
POCKET_WIDTH = 30.0
POCKET_LENGTH = 40.0
POCKET_DEPTH = PLATE_THICKNESS * 0.6
POCKET_GAP = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_ROWS = 1
HOLE_COLS = 4
RIB_WIDTH = 4.0
RIB_DEPTH = 2.0
RIB_SPACING = 15.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
pocket_tool = s3d.extrude("Underside pocket", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH)
pocket_frames = [s3d.Frame((-(POCKET_GAP + POCKET_WIDTH) / 2, 0, 0)), s3d.Frame(((POCKET_GAP + POCKET_WIDTH) / 2, 0, 0))]
s3d.cut(plate, s3d.at(pocket_tool, on=pocket_frames))

rib_count = int(PLATE_WIDTH // RIB_SPACING)
rib_tool = s3d.extrude("Top groove", s3d.rect(RIB_WIDTH, PLATE_DEPTH * 0.6), RIB_DEPTH)
rib_frames = s3d.grid(rib_count, 1, RIB_SPACING, on=plate.face("top"))
s3d.cut(plate, s3d.at(rib_tool, on=rib_frames, z=-RIB_DEPTH))

hole_center = -HOLE_SPACING * 1.5
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING).move(x=hole_center))