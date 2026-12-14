import sand3d as s3d

OUTER_DIAMETER = 20
WALL_THICKNESS = 1
VERTICAL_LEG = 900
BEND_RADIUS = 100
HORIZONTAL_END = 3000

path = s3d.spline([(-1495, -500, 0), (-1495, 400, 0), (-1465.71, 470.71, 0), (-1395, 500, 0), (1505, 500, 0)], tangents=((0, 1, 0), (1, 0, 0)))
tube = s3d.sweep("SweptTube", s3d.circle(OUTER_DIAMETER), path)
s3d.shell(tube, WALL_THICKNESS)
s3d.transform(tube, z=OUTER_DIAMETER / 2)