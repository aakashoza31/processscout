import sand3d as s3d

WIDTH = 25.4
DEPTH = 50.8
HEIGHT = 146.1
WALL = 3.0
FLOOR = 3.0
BODY_HEIGHT = 120.0
EAR_THICKNESS = 3.0
EAR_HEIGHT = HEIGHT - BODY_HEIGHT
HOLE_D = 5.0

body = s3d.box("channel", WIDTH, DEPTH, BODY_HEIGHT)
inside = s3d.at(s3d.box("channel cavity", WIDTH - 2 * WALL, DEPTH - 2 * WALL, BODY_HEIGHT - FLOOR), z=FLOOR)
s3d.cut(body, inside)
# Side flanges rise above the trough and carry long openings.
ear = s3d.box("side ear", EAR_THICKNESS, DEPTH, EAR_HEIGHT)
ear = s3d.at(ear, x=WIDTH / 2 - EAR_THICKNESS / 2, z=BODY_HEIGHT)
other_ear = s3d.transform(s3d.copy(ear), mirror="x")
s3d.join(body, ear, other_ear)
