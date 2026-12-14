import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_WIDTH = 40.0
OVERALL_THICKNESS = 6.0
CUTOUT_LENGTH = 15.0
CUTOUT_WIDTH = 20.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 30.0
RIB_THICKNESS = 2.0
RIB_OFFSET = 20.0

plate = s3d.extrude("plate", s3d.rect(OVERALL_WIDTH, OVERALL_LENGTH), OVERALL_THICKNESS)
s3d.chamfer(plate, CHAMFER_SIZE, edges="side", angle=45)
cutout = s3d.extrude("cutout", s3d.rect(CUTOUT_WIDTH, CUTOUT_LENGTH), OVERALL_THICKNESS + 2 * CHAMFER_SIZE, on=s3d.Frame((0, 0, -CHAMFER_SIZE)))
s3d.cut(plate, cutout)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(4, 1, HOLE_SPACING))
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RIB_THICKNESS)
ribs = s3d.at(rib, on=[s3d.Frame((-RIB_OFFSET, 0, -RIB_THICKNESS)), s3d.Frame((RIB_OFFSET, 0, -RIB_THICKNESS))])
s3d.join(plate, ribs)
s3d.transform(plate, z=RIB_THICKNESS)
