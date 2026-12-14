import sand3d as s3d
import math

PLATE_WIDTH = 70.0
PLATE_DEPTH = 40.0
PLATE_THICKNESS = 4.0
RIB_HEIGHT = 1.5
RIB_WIDTH = 3.0
RIB_OFFSET = 1.0
HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 12.0
TAB_HEIGHT = 6.0
TAB_HOLE_DIAMETER = 3.0
TAB_OFFSET = 2.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH), PLATE_THICKNESS), z=4)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top bottom")
s3d.hole(plate, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))
rib_x = -PLATE_WIDTH / 2 + RIB_OFFSET + RIB_WIDTH / 2
rib_length = PLATE_DEPTH - 2 * RIB_OFFSET
rib = s3d.at(s3d.box("rib", RIB_WIDTH, rib_length, RIB_HEIGHT), x=rib_x, z=8)
s3d.join(plate, rib)
notch_width = RIB_WIDTH - 0.6
notch_length = PLATE_DEPTH - 2 * RIB_OFFSET - 4
notch_depth = 0.8
notch = s3d.at(s3d.box("underside notch", notch_width, notch_length, notch_depth + 0.2), z=4 + notch_depth / 2)
s3d.cut(plate, notch)
tab_x = PLATE_WIDTH / 2 - TAB_OFFSET - TAB_WIDTH / 2
tab = s3d.at(s3d.box("mounting tab", TAB_WIDTH, TAB_HEIGHT, PLATE_THICKNESS), x=tab_x, z=0.01)
s3d.join(plate, tab)
s3d.hole(plate, TAB_HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.local(plate, x=tab_x, z=4))