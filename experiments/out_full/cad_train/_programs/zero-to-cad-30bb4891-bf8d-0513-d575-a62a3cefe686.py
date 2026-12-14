import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
PAD_DIAMETER = 30.0
PAD_HEIGHT = 8.0
STUD_OFFSET_X = 15.0
STUD_OFFSET_Y = 10.0
STUD_SHANK_DIA = 4.0
STUD_SHANK_LEN = 6.0
HEAD_DIA = 8.0
HEAD_DEPTH = 2.0
RIB_HEIGHT = 1.0
RIB_WIDTH = 8.0
CHAMFER_SIZE = 0.5

plate = s3d.box("base_plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
pad = s3d.at(s3d.cylinder("central_pad", PAD_DIAMETER, PAD_HEIGHT), z=PLATE_THICKNESS)
rib_x = s3d.at(s3d.box("rib_horizontal", PAD_DIAMETER, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS + PAD_HEIGHT)
rib_y = s3d.at(s3d.box("rib_vertical", RIB_WIDTH, PAD_DIAMETER, RIB_HEIGHT), z=PLATE_THICKNESS + PAD_HEIGHT)
s3d.join(plate, pad, rib_x, rib_y)
studs = s3d.grid(2, 2, PLATE_LENGTH - 2 * STUD_OFFSET_X, PLATE_WIDTH - 2 * STUD_OFFSET_Y)
s3d.hole(plate, STUD_SHANK_DIA, on=studs.move(z=0), depth=PLATE_THICKNESS + STUD_SHANK_LEN)
shanks = s3d.at(s3d.cylinder("stud_shanks", STUD_SHANK_DIA, STUD_SHANK_LEN + HEAD_DEPTH), on=studs, z=PLATE_THICKNESS - HEAD_DEPTH)
s3d.join(plate, shanks)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side")