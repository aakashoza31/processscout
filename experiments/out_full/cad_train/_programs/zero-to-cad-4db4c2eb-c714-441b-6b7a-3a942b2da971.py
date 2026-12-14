import sand3d as s3d

OUTER_RADIUS = 40.0
BRACKET_HEIGHT = 30.0
WALL_THICKNESS = 8.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
GROOVE_RADIUS = 6.0
GROOVE_OFFSET = WALL_THICKNESS / 2
STUD_DIAMETER = 8.0
STUD_LENGTH = 12.0
CHAMFER_DISTANCE = 2.0

body = s3d.extrude("bracket", s3d.circle(2 * OUTER_RADIUS), BRACKET_HEIGHT)
s3d.hole(body, 2 * INNER_RADIUS)
groove_center_radius = OUTER_RADIUS - GROOVE_OFFSET - GROOVE_RADIUS
s3d.hole(body, 2 * GROOVE_RADIUS, on=(groove_center_radius, 0))

stud_total_length = STUD_LENGTH + WALL_THICKNESS / 2
stud_center_radius = OUTER_RADIUS - WALL_THICKNESS / 2
stud = s3d.cylinder("radial stud", STUD_DIAMETER, stud_total_length)
studs = s3d.at(stud, on=s3d.ring(2, stud_center_radius, start=0, angle=180), z=BRACKET_HEIGHT / 2, ry=90)
s3d.join(body, studs)
