import sand3d as s3d
OUTER_RADIUS = 20.0
CAVITY_RADIUS = 10.0
PART_DEPTH = 15.0
CAVITY_DEPTH = 12.0
POLYGON_COUNT = 13
MESH_SEGMENTS = 64
body = s3d.extrude("PolygonBody", s3d.polygon(POLYGON_COUNT, 2 * OUTER_RADIUS), PART_DEPTH)
s3d.hole(body, 2 * CAVITY_RADIUS, depth=CAVITY_DEPTH, on=s3d.Frame((0, 0, 0), normal=(0, 0, -1)))