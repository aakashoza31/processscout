import sand3d as s3d

LENGTH = 130
HEIGHT = 40
THICKNESS = 8
LARGE_HOLE_RADIUS = 16
LARGE_HOLE_X = 40
SMALL_HOLE_RADIUS = 2
SMALL_HOLE_DEPTH = 10
SMALL_HOLE_PITCH = 40
WINDOW_LEFT = -10
WINDOW_RIGHT = 6
WINDOW_BOTTOM = -5
WINDOW_TOP = 13
WINDOW_RADIUS = 4

part = s3d.box("Part", LENGTH, HEIGHT, THICKNESS)
s3d.hole(part, 2 * LARGE_HOLE_RADIUS, on=[(-LARGE_HOLE_X, 0), (LARGE_HOLE_X, 0)])
s3d.hole(part, 2 * SMALL_HOLE_RADIUS, depth=SMALL_HOLE_DEPTH, on=[s3d.Frame((-60, 20, 4), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((-20, 20, 4), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((20, 20, 4), normal=(0, -1, 0), up=(0, 0, 1)), s3d.Frame((60, 20, 4), normal=(0, -1, 0), up=(0, 0, 1))])
window = s3d.extrude("RoundedWindow", s3d.rect(WINDOW_RIGHT - WINDOW_LEFT, WINDOW_TOP - WINDOW_BOTTOM, r=WINDOW_RADIUS), THICKNESS * 2)
window = s3d.at(window, x=(WINDOW_LEFT + WINDOW_RIGHT) / 2, y=(WINDOW_BOTTOM + WINDOW_TOP) / 2, z=0)
s3d.cut(part, window)