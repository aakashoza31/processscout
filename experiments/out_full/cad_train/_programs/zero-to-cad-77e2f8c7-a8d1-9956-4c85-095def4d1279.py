import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
STUD_DIAMETER = 8.0
STUD_HEIGHT = 12.0
STUD_HOLE_DIAMETER = 4.0
STUD_MARGIN = 10.0
CHAMFER_SIZE = 0.8

base = s3d.box("Result", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(base, SLOT_WIDTH, depth=PLATE_THICKNESS, on=(0, 0))
# The source slot has square ends, so cut it with a rectangular pocket.
s3d.pocket(base, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=PLATE_THICKNESS, on=base.face("top"))
s3d.chamfer(base, CHAMFER_SIZE, edges="all", angle=1.0)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.chamfer(rib, CHAMFER_SIZE, edges="all", angle=1.0)
s3d.join(base, rib)
studs = s3d.at(s3d.cylinder("Stud", STUD_DIAMETER, STUD_HEIGHT), z=PLATE_THICKNESS, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * STUD_MARGIN, PLATE_WIDTH - 2 * STUD_MARGIN))
s3d.join(base, studs)
s3d.hole(base, STUD_HOLE_DIAMETER, depth=PLATE_THICKNESS + STUD_HEIGHT, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * STUD_MARGIN, PLATE_WIDTH - 2 * STUD_MARGIN))