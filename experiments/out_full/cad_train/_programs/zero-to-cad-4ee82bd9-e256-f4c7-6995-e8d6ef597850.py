import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
GROOVE_WIDTH = 30.0
GROOVE_DEPTH = 4.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 12.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
EMBED_DEPTH = 0.2

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
groove = s3d.extrude("V groove cutter", s3d.poly([(0, -GROOVE_WIDTH / 2), (0, GROOVE_WIDTH / 2), (-GROOVE_DEPTH, 0)]), PLATE_LENGTH, both=True)
groove = s3d.transform(groove, ry=90)
s3d.cut(plate, groove)
rib = s3d.box("Rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT + EMBED_DEPTH)
rib = s3d.at(rib, z=PLATE_THICKNESS - EMBED_DEPTH)
ribs = s3d.at(rib, on=s3d.grid(1, 2, 0, PLATE_WIDTH - 2 * RIB_SPACING))
s3d.join(plate, ribs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, PLATE_LENGTH - 2 * HOLE_OFFSET))