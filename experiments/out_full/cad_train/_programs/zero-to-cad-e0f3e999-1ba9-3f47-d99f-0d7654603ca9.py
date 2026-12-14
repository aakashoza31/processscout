import sand3d as s3d
OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 50.0
PLATE_THICKNESS = 6.0
SLOT_LENGTH = 40.0
SLOT_WIDTH = 10.0
SLOT_DEPTH = 4.0
RIB_HEIGHT = 2.0
RIB_WIDTH = 3.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 20.0
NOTCH_WIDTH = 5.0
NOTCH_DEPTH = 2.0
plate = s3d.extrude("plate", s3d.ellipse(OVERALL_LENGTH, OVERALL_WIDTH), PLATE_THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("notch", NOTCH_DEPTH, NOTCH_WIDTH, PLATE_THICKNESS + 1.0), x=OVERALL_LENGTH / 2 - NOTCH_DEPTH, z=-(PLATE_THICKNESS + 1.0) / 2))
s3d.pocket(plate, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=SLOT_DEPTH)
rib = s3d.at(s3d.extrude("rib", s3d.ellipse(OVERALL_LENGTH - 2 * RIB_WIDTH, OVERALL_WIDTH - 2 * RIB_WIDTH), RIB_HEIGHT), z=PLATE_THICKNESS - RIB_HEIGHT)
s3d.join(plate, rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_OFFSET))
s3d.chamfer(plate, CHAMFER_SIZE, edges=["notch.side", "pocket.side"])