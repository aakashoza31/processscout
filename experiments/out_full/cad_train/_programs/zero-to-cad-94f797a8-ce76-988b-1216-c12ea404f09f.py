import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_WIDTH = 20.0
PLATE_THICKNESS = 3.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 10.0
EDGE_ROLL_RADIUS = PLATE_THICKNESS / 2.0
CHAMFER_SIZE = 0.5
TAB_LENGTH = 6.0
TAB_WIDTH = 8.0

plate = s3d.at(s3d.extrude("RailPlate", s3d.rect(RAIL_LENGTH, RAIL_WIDTH), PLATE_THICKNESS), z=PLATE_THICKNESS)
s3d.fillet(plate, EDGE_ROLL_RADIUS, edges="top")
s3d.chamfer(plate, CHAMFER_SIZE, edges="bottom")
tabs = s3d.at(s3d.box("MountingTab", TAB_LENGTH, TAB_WIDTH, PLATE_THICKNESS), on=s3d.grid(2, 1, RAIL_LENGTH - TAB_LENGTH))
s3d.join(plate, tabs)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(10, 1, HOLE_SPACING).move(x=-45.0))