import sand3d as s3d

RADIUS = 6.35
THICKNESS = 2.54
EDGE_ROUND = 0.2032

part = s3d.cylinder("Part", RADIUS * 2, THICKNESS)
s3d.fillet(part, EDGE_ROUND)
