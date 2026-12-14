import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 6.0
TAPER_CHAMFER = 2.0
PAD_DIAMETER = 20.0
PAD_HEIGHT = 3.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 15.0
RIM_THICKNESS = 2.0
EDGE_DEBURR_CHAMFER = 0.5

base = s3d.box("Part", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, TAPER_CHAMFER, edges="top")
num_ribs = 5
rib_length = PLATE_WIDTH - 2 * RIM_THICKNESS
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), on=s3d.grid(num_ribs, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(base, ribs)
pad = s3d.at(s3d.cylinder("pad", PAD_DIAMETER, PAD_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, pad)
s3d.hole(base, HOLE_DIAMETER, on=[(HOLE_SPACING / 2, HOLE_SPACING / 2), (-HOLE_SPACING / 2, HOLE_SPACING / 2), (HOLE_SPACING / 2, -HOLE_SPACING / 2), (-HOLE_SPACING / 2, -HOLE_SPACING / 2)])
s3d.chamfer(base, EDGE_DEBURR_CHAMFER, edges="top")