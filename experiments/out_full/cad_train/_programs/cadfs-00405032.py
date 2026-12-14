import sand3d as s3d

X_MIN = -29.16
X_MAX = 53.95
Y_MIN = -36.45
Y_MAX = 19.32
DEPTH = 25.4
CORNER_RADIUS = 5.08
WALL_THICKNESS = 2.54
HOLE_DIAMETER = 16.67
HOLE_Y = -11.75
HOLE_Z = 7.39
RIB_X_MIN = -27.3
RIB_X_MAX = -26.36
RIB_Y_MIN = -13.88
RIB_Y_MAX = 8.47

WIDTH = X_MAX - X_MIN
HEIGHT = Y_MAX - Y_MIN

body = s3d.extrude("Enclosure", s3d.rect(WIDTH, HEIGHT), DEPTH)
body = s3d.at(body, x=(X_MIN + X_MAX) / 2, y=(Y_MIN + Y_MAX) / 2)
s3d.fillet(body, CORNER_RADIUS, edges="side")
cavity = s3d.extrude("Cavity", s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), DEPTH - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, x=(X_MIN + X_MAX) / 2, y=(Y_MIN + Y_MAX) / 2, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, HOLE_Y, HOLE_Z), normal=(1, 0, 0)))
rib = s3d.extrude("Rib", s3d.rect(RIB_X_MAX - RIB_X_MIN, RIB_Y_MAX - RIB_Y_MIN), DEPTH)
rib = s3d.at(rib, x=(RIB_X_MIN + RIB_X_MAX) / 2, y=(RIB_Y_MIN + RIB_Y_MAX) / 2)
s3d.join(body, rib)