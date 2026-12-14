import sand3d as s3d

OVERALL_LENGTH = 80
OVERALL_WIDTH = 50
OVERALL_HEIGHT = 20
PLATE_MARGIN = 10
PLATE_RECESS_DEPTH = 3
CHAMFER_DIST = 1.2
COUNTERSINK_DIAMETER = 6
COUNTERSINK_DEPTH = 3
COUNTERSINK_ANGLE = 82
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_OFFSET = 5

plate_len = OVERALL_LENGTH - 2 * PLATE_MARGIN
plate_wid = OVERALL_WIDTH - 2 * PLATE_MARGIN
hole_x = plate_len / 2 - 8
hole_y = plate_wid / 2 - 8
base = s3d.extrude("Base", s3d.rect(OVERALL_LENGTH, OVERALL_WIDTH, chamfer=CHAMFER_DIST), OVERALL_HEIGHT)
s3d.pocket(base, s3d.rect(plate_len, plate_wid), depth=PLATE_RECESS_DEPTH, on=base.face("top"))
s3d.hole(base, COUNTERSINK_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, plate_wid), RIB_HEIGHT), on=s3d.grid(2, 1, OVERALL_LENGTH - 2 * RIB_OFFSET - RIB_WIDTH), z=0)
s3d.join(base, ribs)