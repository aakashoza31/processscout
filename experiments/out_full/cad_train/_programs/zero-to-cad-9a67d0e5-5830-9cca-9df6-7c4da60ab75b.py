import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_LENGTH = 80.0
PLATE_THICKNESS = 8.0
CORNER_FILLET = 4.0
HEX_FLAT_TO_FLAT = 12.0
HEX_DEPTH = 4.0
HOLE_DIAMETER = 4.5
HOLE_CIRCLE_RADIUS = 20.0
HOLE_COUNT = 6
TAB_WIDTH = 12.0
TAB_LENGTH = 20.0
TAB_THICKNESS = PLATE_THICKNESS
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 12.0
OUTER_FILLET = 2.0
BOTTOM_CHAMFER = 1.0

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH, r=CORNER_FILLET), PLATE_THICKNESS)
side_tabs = s3d.at(s3d.box("side tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), on=s3d.ring(2, (PLATE_WIDTH + TAB_WIDTH) / 2))
end_frames = s3d.ring(2, (PLATE_LENGTH + TAB_LENGTH) / 2, start=90, angle=180).turn(rz=90)
end_tabs = s3d.at(s3d.box("end tab", TAB_WIDTH, TAB_LENGTH, TAB_THICKNESS), on=end_frames)
s3d.join(plate, side_tabs, end_tabs)
s3d.pocket(plate, s3d.polygon(6, HEX_FLAT_TO_FLAT), depth=HEX_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS))
s3d.chamfer(plate, BOTTOM_CHAMFER, edges="bottom")
s3d.fillet(plate, OUTER_FILLET, edges="top")