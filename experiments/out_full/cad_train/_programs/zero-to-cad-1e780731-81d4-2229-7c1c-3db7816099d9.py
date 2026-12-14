import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 5
TAB_LENGTH = 50
TAB_WIDTH = 30
TAB_HEIGHT = 12
TAB_FILLET_RADIUS = 2
EDGE_CHAMFER = 1
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_EDGE = 10
RIB_WIDTH = 6
RIB_HEIGHT = 4
RIB_SPACING = 20
RIB_ROWS = 2
RIB_COLUMNS = 3
RIB_MARGIN = 15
POCKET_MARGIN = 5
POCKET_DEPTH = 4

plate = s3d.at(s3d.box("base plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS), z=4)
s3d.chamfer(plate, EDGE_CHAMFER, angle=30)
tab = s3d.at(s3d.box("raised tab", TAB_LENGTH, TAB_WIDTH, TAB_HEIGHT), z=PLATE_THICKNESS + 4)
s3d.fillet(tab, TAB_FILLET_RADIUS)
s3d.join(plate, tab)
s3d.hole(plate, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, PLATE_LENGTH - 2 * MOUNT_HOLE_EDGE, PLATE_WIDTH - 2 * MOUNT_HOLE_EDGE))
ribs = s3d.at(s3d.box("underside ribs", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT + EDGE_CHAMFER / 10), on=s3d.grid(RIB_COLUMNS, RIB_ROWS, RIB_SPACING, RIB_SPACING), z=0)
s3d.join(plate, ribs)
s3d.pocket(plate, s3d.rect(TAB_LENGTH - 2 * POCKET_MARGIN, TAB_WIDTH - 2 * POCKET_MARGIN), depth=POCKET_DEPTH, on=plate.face("top"))
s3d.chamfer(plate, TAB_FILLET_RADIUS / 2, angle=45)