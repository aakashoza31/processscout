import sand3d as s3d

PLATE_HALF_WIDTH = 1
PLATE_HEIGHT = 70
PLATE_DEPTH = 100
EDGE_RADIUS = 2

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
plate = s3d.at(plate, z=2)
rounded_edge = s3d.cylinder("RoundedEdge", 2 * EDGE_RADIUS, PLATE_HEIGHT)
rounded_edge = s3d.at(rounded_edge, on=s3d.Frame((0, -PLATE_HEIGHT / 2, 0), normal=(0, 1, 0)))
s3d.join(plate, rounded_edge)