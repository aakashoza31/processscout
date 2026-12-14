import sand3d as s3d

TRIANGLE_BASE = 65.7
TRIANGLE_APEX_X = 24.83
TRIANGLE_HEIGHT = 27.03
CORNER_RADIUS = 4.0
EXTRUSION_DEPTH = 8.0

points = [(-TRIANGLE_BASE / 2, -TRIANGLE_HEIGHT / 2), (TRIANGLE_BASE / 2, -TRIANGLE_HEIGHT / 2), (TRIANGLE_APEX_X - TRIANGLE_BASE / 2, TRIANGLE_HEIGHT / 2)]
part = s3d.extrude("part", s3d.poly(points), EXTRUSION_DEPTH)
boss = s3d.extrude("corner boss", s3d.circle(2 * CORNER_RADIUS), EXTRUSION_DEPTH)
bosses = [s3d.at(s3d.copy(boss), x=x, y=y) for x, y in points]
s3d.delete(boss)
s3d.join(part, bosses)
