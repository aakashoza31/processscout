import sand3d as s3d
PLATE_WIDTH = 25.0
PLATE_HEIGHT = 25.0
PLATE_THICKNESS = 3.0
CIRCLE_RADIUS = 3.2
CYLINDER_DEPTH = 11.0
RIB_START_X = 6.5
RIB_END_X = 9.67
RIB_END_Y = 9.0
RIB_DEPTH = 5.25
FILLET_RADIUS = 1.0
plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT), x=12.5, y=1.5)
left_rib = s3d.extrude("Left rib", [(RIB_START_X, PLATE_THICKNESS), (12.5, PLATE_THICKNESS), (RIB_END_X, RIB_END_Y)], RIB_DEPTH)
right_rib = s3d.extrude("Right rib", [(12.5, PLATE_THICKNESS), (PLATE_WIDTH - RIB_START_X, PLATE_THICKNESS), (PLATE_WIDTH - RIB_END_X, RIB_END_Y)], RIB_DEPTH)
boss = s3d.at(s3d.cylinder("Boss", CIRCLE_RADIUS * 2, CYLINDER_DEPTH), x=12.5, y=7.5)
plate = s3d.join(plate, left_rib, right_rib, boss)
s3d.chamfer(plate, FILLET_RADIUS, angle=25)
s3d.at(plate, x=-12.5, y=-5.5)