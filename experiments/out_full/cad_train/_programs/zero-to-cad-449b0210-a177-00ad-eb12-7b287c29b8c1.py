import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 60.0
PLATE_THICKNESS = 2.0
HOLE_SIZE = 8.0
HOLE_SPACING = 15.0
HOLE_MARGIN = 12.0
CHAMFER_DISTANCE = 0.4
RIB_WIDTH = 20.0
RIB_HEIGHT = 5.0
RIB_THICKNESS = 1.0
TAB_LENGTH = 6.0
TAB_THICKNESS = 1.0
TAB_WIDTH = 10.0

plate = s3d.at(s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS), z=1, x=-0.25)
s3d.pocket(plate, s3d.rect(HOLE_SIZE, HOLE_SIZE, chamfer=CHAMFER_DISTANCE), depth=PLATE_THICKNESS, on=s3d.grid(4, 1, HOLE_SPACING, on=plate.face("top")))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=0, x=-0.25)
tab = s3d.at(s3d.box("tab", TAB_THICKNESS, TAB_WIDTH, TAB_LENGTH), x=39.75, z=2)
s3d.join(plate, rib, tab)