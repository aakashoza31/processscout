import sand3d as s3d

BRACKET_OUTER_RADIUS = 40.0
WALL_THICKNESS = 5.0
BRACKET_HEIGHT = 30.0
CHAMFER_SIZE = 1.0

body = s3d.extrude("Bracket", s3d.circle(BRACKET_OUTER_RADIUS * 2), BRACKET_HEIGHT)
s3d.hole(body, (BRACKET_OUTER_RADIUS - WALL_THICKNESS) * 2)
s3d.chamfer(body, CHAMFER_SIZE, angle=30)
rib = s3d.at(s3d.box("Rib", 3.0, 15.0, 6.0), x=BRACKET_OUTER_RADIUS, z=-3.0)
s3d.chamfer(rib, CHAMFER_SIZE)
s3d.join(body, rib)