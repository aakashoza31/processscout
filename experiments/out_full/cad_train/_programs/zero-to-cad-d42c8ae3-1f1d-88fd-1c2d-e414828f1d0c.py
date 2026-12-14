import sand3d as s3d

PLATE_LENGTH = 80
PLATE_WIDTH = 60
PLATE_THICKNESS = 8
FLANGE_WIDTH = 10
PAD_LENGTH = 30
PAD_WIDTH = 20
PAD_HEIGHT = 6
WALL_THICKNESS = 2
HOLE_DIAMETER = 6
HOLE_SPACING = 25
CHAMFER_SIZE = 1
RIB_WIDTH = 5
TAB_LENGTH = 15
TAB_WIDTH = 10
TAB_HOLE_DIA = 4

outer_len = PLATE_LENGTH + 2 * FLANGE_WIDTH
outer_wid = PLATE_WIDTH + 2 * FLANGE_WIDTH
tab_x_offset = outer_len / 2 - TAB_LENGTH / 2
cavity_length = outer_len - 2 * WALL_THICKNESS
cavity_width = outer_wid - 2 * WALL_THICKNESS
cavity_height = PLATE_THICKNESS - 2 * WALL_THICKNESS
pad_cavity_length = PAD_LENGTH - 2 * WALL_THICKNESS
pad_cavity_width = PAD_WIDTH - 2 * WALL_THICKNESS
pad_cavity_height = PAD_HEIGHT - WALL_THICKNESS
base = s3d.box('base', outer_len, outer_wid, PLATE_THICKNESS)
pad = s3d.at(s3d.box('pad', PAD_LENGTH, PAD_WIDTH, PAD_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, pad)
cavity = s3d.at(s3d.box('cavity', cavity_length, cavity_width, cavity_height), z=WALL_THICKNESS)
s3d.cut(base, cavity)
pad_cavity = s3d.at(s3d.box('pad cavity', pad_cavity_length, pad_cavity_width, pad_cavity_height), z=PLATE_THICKNESS - WALL_THICKNESS)
s3d.cut(base, pad_cavity)
rib1 = s3d.box('long rib', PLATE_LENGTH, RIB_WIDTH, PLATE_THICKNESS)
rib2 = s3d.box('cross rib', RIB_WIDTH, PLATE_WIDTH, PLATE_THICKNESS)
tab = s3d.at(s3d.box('tab', TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), x=tab_x_offset)
s3d.join(base, rib1, rib2, tab)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING))
s3d.hole(base, TAB_HOLE_DIA, on=(tab_x_offset, 0))
s3d.chamfer(base, CHAMFER_SIZE, edges='side', angle=45)