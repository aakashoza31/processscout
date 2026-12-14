import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 10.0
TAB_LENGTH = 15.0
TAB_WIDTH = 20.0
RIB_HEIGHT = 3.0
RIB_THICKNESS = 5.0
CHAMFER_SIZE = 1.0

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), x=-PLATE_LENGTH / 2 + TAB_LENGTH / 2, z=PLATE_THICKNESS / 2)
rib_length = PLATE_LENGTH - 10.0
rib_center_y = PLATE_WIDTH / 4
rib_z = PLATE_THICKNESS / 2 + RIB_HEIGHT / 2
rib1 = s3d.at(s3d.box("rib 1", RIB_THICKNESS, rib_length, RIB_HEIGHT), y=rib_center_y, z=rib_z)
rib2 = s3d.at(s3d.box("rib 2", RIB_THICKNESS, rib_length, RIB_HEIGHT), y=-rib_center_y, z=rib_z)
s3d.join(base, tab, rib1, rib2)