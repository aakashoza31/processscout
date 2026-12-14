import sand3d as s3d

OUTER_RADIUS = 57.15
HOLE_RADIUS = 2.54
DEPTH = 15.24
TOOTH_COUNT = 120

s3d.gear("toothed_extrusion", TOOTH_COUNT, 2 * OUTER_RADIUS / (TOOTH_COUNT + 2), DEPTH, bore=2 * HOLE_RADIUS)