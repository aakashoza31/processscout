import sand3d as s3d

OUTER_WIDTH = 80.0
OUTER_HEIGHT = 80.0
THICKNESS = 5.0
CORNER_RADIUS = 8.0
RIDGE_DIAMETER = 30.0
RIDGE_HEIGHT = 2.0
VENT_LENGTH = 70.0
VENT_WIDTH = 6.0
CHAMFER_DIST = 1.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_OFFSET = 12.0

plate = s3d.extrude("Plate", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT, chamfer=CORNER_RADIUS), THICKNESS)
horizontal = s3d.extrude("HorizontalSlot", s3d.slot(VENT_LENGTH, VENT_WIDTH), THICKNESS)
vertical = s3d.at(s3d.extrude("VerticalSlot", s3d.slot(VENT_LENGTH, VENT_WIDTH), THICKNESS), rz=90)
plate = s3d.cut(plate, horizontal, vertical)
plate = s3d.chamfer(plate, CHAMFER_DIST, edges="top")