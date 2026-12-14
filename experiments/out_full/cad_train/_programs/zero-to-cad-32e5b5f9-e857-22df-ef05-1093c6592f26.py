import sand3d as s3d

OUTER_RADIUS = 50
WALL_THICKNESS = 8
BASE_THICKNESS = 20
INNER_BORE_RADIUS = 15
CHAMFER_DIST = 2
HOLE_DIA = 5
TAP_DIA = 4.5
HOLE_DEPTH = BASE_THICKNESS
NUM_HOLES = 12

body = s3d.cylinder("Spacer", 2 * (OUTER_RADIUS + WALL_THICKNESS), BASE_THICKNESS)
cavity = s3d.at(s3d.cylinder("Interior_cavity", 2 * OUTER_RADIUS, BASE_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, 2 * INNER_BORE_RADIUS)
s3d.hole(body, 2 * (INNER_BORE_RADIUS + CHAMFER_DIST), depth=CHAMFER_DIST, on=body.face("top"))
rim = s3d.at(s3d.cylinder("Outer_rim_chamfer", 2 * (OUTER_RADIUS + WALL_THICKNESS + CHAMFER_DIST), CHAMFER_DIST), z=BASE_THICKNESS - CHAMFER_DIST)
s3d.cut(body, rim)
s3d.hole(body, HOLE_DIA, depth=HOLE_DEPTH + 2 * CHAMFER_DIST, on=s3d.ring(NUM_HOLES, OUTER_RADIUS))