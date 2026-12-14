import sand3d as s3d
OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
RIB_HEIGHT = 12.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 15.0
POCKET_LENGTH = 40.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0
CHAMFER_SIZE = 1.0

interior_length = OUTER_LENGTH - 2 * WALL_THICKNESS
interior_width = OUTER_WIDTH - 2 * WALL_THICKNESS
rib_count = int((interior_length + RIB_SPACING) // RIB_SPACING)
rib_center_z = OUTER_HEIGHT / 2

base = s3d.box("Result", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
s3d.chamfer(base, CHAMFER_SIZE, angle=45)
interior = s3d.at(s3d.box("Interior cutter", interior_length, interior_width, OUTER_HEIGHT + 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(base, interior)

def rib_row(side):
    y_position = side * (OUTER_WIDTH / 2 - RIB_THICKNESS / 2)
    ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING).move(y=y_position), z=rib_center_z - RIB_HEIGHT / 2)
    s3d.join(base, ribs)

rib_row(-1)
rib_row(1)