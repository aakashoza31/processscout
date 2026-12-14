import sand3d as s3d

LENGTH = 1041.4
WIDTH = 355.6
THICKNESS = 25.4
TOP_EDGE_RADIUS = 5.08
FILLET_SEGMENTS = 6

part = s3d.box("Part", LENGTH, WIDTH, THICKNESS)
s3d.fillet(part, TOP_EDGE_RADIUS, edges="top")