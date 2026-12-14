import sand3d as s3d
import math

LENGTH = 60
OUTER_HALF_WIDTH = 16
OUTER_HALF_DEPTH = 10
OUTER_CORNER_RADIUS = 5
INNER_HALF_WIDTH = 13.5
INNER_HALF_DEPTH = 7.5
INNER_CORNER_RADIUS = 2.5
WINDOW_HEIGHT = 44
WINDOW_WIDTH = 20
WINDOW_CENTER_HEIGHT = 30
WINDOW_CUT_DEPTH = 25
HOLE_RADIUS = 2
HOLE_HEIGHT_LOW = 36.5
HOLE_HEIGHT_HIGH = 52.5
END_HOLE_HEIGHT = 56.5
END_HOLE_SPACING = 8

body = s3d.extrude("Part", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_DEPTH, r=OUTER_CORNER_RADIUS), LENGTH)
body = s3d.at(body, z=-0.3794)
s3d.fillet(body, OUTER_CORNER_RADIUS, edges="top bottom")
inner = s3d.extrude("Inner opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_DEPTH, r=INNER_CORNER_RADIUS), LENGTH + 2)
inner = s3d.at(inner, z=-1)
s3d.fillet(inner, INNER_CORNER_RADIUS, edges="top bottom")
s3d.cut(body, inner)
window = s3d.box("Window cutter", WINDOW_WIDTH, 2 * WINDOW_CUT_DEPTH, WINDOW_HEIGHT)
window = s3d.at(window, z=WINDOW_CENTER_HEIGHT - WINDOW_HEIGHT / 2)
s3d.cut(body, window)
s3d.hole(body, 2 * HOLE_RADIUS, on=[s3d.Frame((0, 0, HOLE_HEIGHT_LOW), normal=(1, 0, 0)), s3d.Frame((0, 0, HOLE_HEIGHT_HIGH), normal=(1, 0, 0))])
s3d.hole(body, 2 * HOLE_RADIUS, on=[s3d.Frame((-END_HOLE_SPACING / 2, 0, END_HOLE_HEIGHT), normal=(0, 1, 0)), s3d.Frame((END_HOLE_SPACING / 2, 0, END_HOLE_HEIGHT), normal=(0, 1, 0))])