import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 8.0
OUTER_OCTAGON_DIA = 30.0
MID_OCTAGON_DIA = 20.0
INNER_OCTAGON_DIA = 10.0
EDGE_FILLET_RADIUS = 2.0
HOLE_CHAMFER = 0.5

plate = s3d.extrude("plate", s3d.polygon(8, PLATE_LENGTH), PLATE_THICKNESS)
plate = s3d.scale(plate, (1, PLATE_WIDTH / PLATE_LENGTH, 1))
plate = s3d.fillet(plate, EDGE_FILLET_RADIUS, edges="side")
s3d.hole(plate, OUTER_OCTAGON_DIA)
