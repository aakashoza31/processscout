import sand3d as s3d
OUTER_RADIUS = 30
WALL_THICKNESS = 2
TOTAL_HEIGHT = 40
RIB_DEPTH = 1.0
RIB_HEIGHT = 3.0
RIB_SPACING = 6.0
BLIND_HOLE_RADIUS = 5
BLIND_HOLE_DEPTH = 20
CHAMFER_DISTANCE = 0.5
body = s3d.cylinder("Hollow body", 2 * OUTER_RADIUS, TOTAL_HEIGHT)
s3d.hole(body, 2 * (OUTER_RADIUS - WALL_THICKNESS), depth=TOTAL_HEIGHT - WALL_THICKNESS)
for z in [6, 12, 18, 24, 30, 36]:
    band = s3d.at(s3d.cylinder("Interior groove cutter", 2 * (OUTER_RADIUS - RIB_DEPTH), RIB_HEIGHT), z=z - RIB_HEIGHT)
    s3d.cut(body, band)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top", angle=45)