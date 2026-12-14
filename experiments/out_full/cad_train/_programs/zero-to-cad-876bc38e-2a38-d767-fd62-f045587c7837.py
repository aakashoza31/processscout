import sand3d as s3d
PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 5.0
CENTRAL_RECESS_RADIUS = 20.0
CENTRAL_RECESS_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 25.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
RIB_WIDTH = 8.0
RIB_LENGTH = 40.0
RIB_HEIGHT = 2.0
RIB_SPACING = 20.0

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
tab = s3d.at(s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_WIDTH), PLATE_THICKNESS), x=-PLATE_LENGTH / 2 + TAB_LENGTH / 2, y=PLATE_WIDTH / 2 + TAB_WIDTH / 2)
s3d.join(plate, tab)
s3d.pocket(plate, s3d.circle(CENTRAL_RECESS_RADIUS * 2), depth=CENTRAL_RECESS_DEPTH, on=plate.face("top"))
s3d.hole(plate, HOLE_DIAMETER, on=[(-HOLE_OFFSET, 0), (HOLE_OFFSET, 0)])
ribs = s3d.at(s3d.extrude("rib", s3d.rect(RIB_WIDTH, RIB_LENGTH), RIB_HEIGHT), x=0, y=0, z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.grid(2, 1, RIB_SPACING * 2))
s3d.join(plate, ribs)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")