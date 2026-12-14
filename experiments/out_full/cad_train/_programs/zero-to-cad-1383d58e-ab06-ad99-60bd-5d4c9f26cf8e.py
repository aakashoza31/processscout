import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 3.0
TAB_WIDTH = 30.0
TAB_HEIGHT = 15.0
TAB_THICKNESS = 4.0
CHAMFER_SIZE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
plate = s3d.at(plate, x=-15, z=1)
outer = s3d.at(s3d.box("rib_outer", PLATE_WIDTH + 2 * RIB_WIDTH, PLATE_DEPTH + 2 * RIB_WIDTH, RIB_HEIGHT), x=-15, z=6)
opening = s3d.at(s3d.box("rib_opening", PLATE_WIDTH, PLATE_DEPTH, RIB_HEIGHT + 0.1), x=-15, z=6)
rib = s3d.cut(outer, opening)
tab = s3d.at(s3d.box("tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT), x=45, z=0)
s3d.join(plate, rib, tab)