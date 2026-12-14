import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CORNER_CHAMFER = 2.0
CENTRAL_POCKET_DIAMETER = 30.0
CENTRAL_POCKET_DEPTH = 4.0
ALIGNMENT_HOLE_DIAMETER = 4.0
ALIGNMENT_HOLE_SPACING = 25.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 10.0
RIB_THICKNESS = 3.0
RIB_OFFSET = 2.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 8.0
TAB_THICKNESS = 2.0

plate = s3d.box("Parametric plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(plate, CORNER_CHAMFER, edges="top")
s3d.hole(plate, CENTRAL_POCKET_DIAMETER, depth=CENTRAL_POCKET_DEPTH, on=plate.face("top"))
s3d.hole(plate, ALIGNMENT_HOLE_DIAMETER, on=[(-ALIGNMENT_HOLE_SPACING, 0), (ALIGNMENT_HOLE_SPACING, 0), (0, -ALIGNMENT_HOLE_SPACING)])
rib_x = PLATE_LENGTH / 2 - RIB_WIDTH / 2 - RIB_OFFSET
rib_y = PLATE_WIDTH / 2 - RIB_HEIGHT / 2 - RIB_OFFSET
rib_frames = [s3d.Frame((rib_x, rib_y, 0)), s3d.Frame((-rib_x, rib_y, 0)), s3d.Frame((rib_x, -rib_y, 0)), s3d.Frame((-rib_x, -rib_y, 0))]
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), on=rib_frames)
s3d.join(plate, ribs)
tab_frames = [s3d.Frame((0, PLATE_WIDTH / 2 + TAB_THICKNESS / 2, 0)), s3d.Frame((0, -PLATE_WIDTH / 2 - TAB_THICKNESS / 2, 0))]
tabs = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS), on=tab_frames)
s3d.join(plate, tabs)