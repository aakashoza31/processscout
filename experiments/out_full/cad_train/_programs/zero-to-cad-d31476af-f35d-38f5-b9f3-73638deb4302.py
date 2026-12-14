import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 3.0
PENTAGON_RADIUS = 20.0
RIB_WIDTH = 5.0
RIB_HEIGHT = PLATE_THICKNESS
CORNER_TAB_LENGTH = 15.0
CORNER_TAB_WIDTH = 10.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 20.0
HOLE_ROWS = 2
HOLE_COLUMNS = 3
CHAMFER_DISTANCE = 0.5

plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
pentagon_cut = s3d.at(s3d.extrude("pentagon cutter", s3d.polygon(5, PENTAGON_RADIUS), PLATE_THICKNESS * 3), z=-PLATE_THICKNESS)
pentagon_cut = s3d.at(pentagon_cut, rz=90)
plate = s3d.cut(plate, pentagon_cut)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side")
vertical_rib = s3d.at(s3d.box("vertical rib", RIB_WIDTH, PLATE_LENGTH, RIB_HEIGHT), z=PLATE_THICKNESS / 2)
horizontal_rib = s3d.at(s3d.box("horizontal rib", PLATE_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS / 2)
s3d.join(plate, vertical_rib, horizontal_rib)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(HOLE_COLUMNS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING))