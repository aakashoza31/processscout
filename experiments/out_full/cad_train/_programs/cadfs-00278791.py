import sand3d as s3d

TRIANGLE_LEG = 39.15
PRISM_HALF_DEPTH = 30.15
HOLE_ROW_HEIGHT = 29.3
HOLE_SPACING = 20.0
SMALL_RADIUS = 3.5
COUNTERBORE_RADIUS = 5.0
SMALL_HOLE_DEPTH = 25.0
COUNTERBORE_DEPTH = 25.0
COUNTERBORE_EXTRA_DEPTH = 3.0

end = s3d.Frame((0, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
profile = s3d.poly([(0, 0), (-TRIANGLE_LEG, 0), (0, TRIANGLE_LEG)])
body = s3d.extrude("triangular_prism", profile, 2 * PRISM_HALF_DEPTH, both=True, on=end)
small_frames = [s3d.Frame((-PRISM_HALF_DEPTH, y, HOLE_ROW_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)) for y in (-HOLE_SPACING, 0, HOLE_SPACING)]
large_frames = [s3d.Frame((PRISM_HALF_DEPTH, y, HOLE_ROW_HEIGHT), normal=(-1, 0, 0), up=(0, 0, 1)) for y in (-HOLE_SPACING, 0, HOLE_SPACING)]
s3d.hole(body, 2 * SMALL_RADIUS, depth=SMALL_HOLE_DEPTH, on=small_frames)
s3d.hole(body, 2 * SMALL_RADIUS, depth=COUNTERBORE_DEPTH, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_EXTRA_DEPTH), on=large_frames)
body = s3d.transform(body, y=-TRIANGLE_LEG / 2)