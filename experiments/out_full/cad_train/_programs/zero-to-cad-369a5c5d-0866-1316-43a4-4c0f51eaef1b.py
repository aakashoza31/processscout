import sand3d as s3d
TUBE_LENGTH = 80.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
FLANGE_EXTENSION = 10.0
FLANGE_THICKNESS = 5.0
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 12.0
HOLE_ROWS = 2
ROW_OFFSET = 6.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
flange_radius = outer_radius + FLANGE_EXTENSION
flange = s3d.revolve("flanged_tube", [(inner_radius, 0), (outer_radius - CHAMFER_DISTANCE, 0), (outer_radius, CHAMFER_DISTANCE), (outer_radius, TUBE_LENGTH), (flange_radius, TUBE_LENGTH), (flange_radius, TUBE_LENGTH + FLANGE_THICKNESS), (inner_radius, TUBE_LENGTH + FLANGE_THICKNESS), (inner_radius, TUBE_LENGTH)])
s3d.hole(flange, HOLE_DIAMETER, on=[(-13, -3), (-1, -3), (11, -3), (-19, 3), (-7, 3), (5, 3), (17, 3)], depth=FLANGE_THICKNESS)