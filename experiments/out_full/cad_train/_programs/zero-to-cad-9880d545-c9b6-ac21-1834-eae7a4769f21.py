import sand3d as s3d

OUTER_LENGTH = 60.0
OUTER_WIDTH = 40.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
RIB_WIDTH = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 6.0
HOLE_DIAMETER = 3.0
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 12.0
CHAMFER_DISTANCE = 0.5

inner_length = OUTER_LENGTH - 2 * WALL_THICKNESS
inner_width = OUTER_WIDTH - 2 * WALL_THICKNESS
inner_height = OUTER_HEIGHT - WALL_THICKNESS
rib_count = int((inner_length + RIB_SPACING) / (RIB_WIDTH + RIB_SPACING))
rib_pitch = RIB_WIDTH + RIB_SPACING
case = s3d.box("enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
interior = s3d.at(s3d.box("interior", inner_length, inner_width, inner_height), z=WALL_THICKNESS)
s3d.cut(case, interior)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, inner_width, RIB_THICKNESS), on=s3d.grid(rib_count, 1, rib_pitch), z=WALL_THICKNESS)
s3d.join(case, ribs)
for y in (-HOLE_SPACING_X / 2, HOLE_SPACING_X / 2):
    for z in (OUTER_HEIGHT / 2 - HOLE_SPACING_Y / 2, OUTER_HEIGHT / 2 + HOLE_SPACING_Y / 2):
        s3d.hole(case, HOLE_DIAMETER, on=s3d.Frame((0, y, z), normal=(1, 0, 0), up=(0, 0, 1)))