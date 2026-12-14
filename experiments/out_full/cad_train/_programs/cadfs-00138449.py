import sand3d as s3d

OUTER_RADIUS = 125.76
INNER_RADIUS = 116.24
WALL_HEIGHT = 45.72
HOLE_RADIUS = 2.15
HOLE_CIRCLE_RADIUS = 121.0
POCKET_DEPTH = 25.4
EDGE_FILLET = 0.762
HOLE_COUNT = 8
CONSTRUCTION_RADIUS = 111.79
CONSTRUCTION_OFFSET = 46.3
BAND_THICKNESS = 3.175
BAND_CENTER_HEIGHT = 22.86

ring = s3d.tube("annular wall", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, WALL_HEIGHT)
s3d.fillet(ring, EDGE_FILLET, edges="all")
pocket_profile = s3d.slot(OUTER_RADIUS - INNER_RADIUS + 2 * EDGE_FILLET, 4 * EDGE_FILLET)
pockets = s3d.extrude("radial recess", pocket_profile, POCKET_DEPTH)
pockets = s3d.at(pockets, z=WALL_HEIGHT - POCKET_DEPTH)
s3d.cut(ring, s3d.at(pockets, on=s3d.ring(HOLE_COUNT, (OUTER_RADIUS + INNER_RADIUS) / 2, start=135)))
s3d.hole(ring, 2 * HOLE_RADIUS, depth=BAND_THICKNESS + 2, on=s3d.ring(HOLE_COUNT, HOLE_CIRCLE_RADIUS, start=135).move(z=BAND_CENTER_HEIGHT - (BAND_THICKNESS + 2) / 2))