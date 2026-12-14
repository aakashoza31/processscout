import sand3d as s3d
import math

LOBE_SPACING = 26.0
OUTER_RADIUS = 14.0
HOLE_RADIUS = 11.0
PLATE_THICKNESS = 7.0
EDGE_FILLET = 2.0

plate = s3d.cylinder("plate", OUTER_RADIUS * 2, PLATE_THICKNESS)
centers = [(0, 0), (0, LOBE_SPACING), (-LOBE_SPACING * math.sqrt(3) / 2, -LOBE_SPACING / 2), (LOBE_SPACING * math.sqrt(3) / 2, -LOBE_SPACING / 2)]
lobes = [s3d.at(s3d.cylinder("lobe", OUTER_RADIUS * 2, PLATE_THICKNESS), x=x, y=y) for x, y in centers[1:]]
s3d.join(plate, lobes)
s3d.hole(plate, HOLE_RADIUS * 2, on=centers)
s3d.fillet(plate, EDGE_FILLET, edges="top bottom")