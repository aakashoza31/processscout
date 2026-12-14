import sand3d as s3d

LENGTH = 110.0
WIDTH = 50.0
HEIGHT = 7.803
WALL = 2.5
CORNER_RADIUS = 5.0
HOLE_DIAMETER = 8.61

# Hole and lettering centres/heights are the source feature coordinates, rounded to 0.01 mm.
HOLE_POSITION = (-48.11, -1.23)
LETTER_POSITIONS = [(3.0, 0.0, 1.85), (1.0, -8.0, 2.15), (1.0, 8.0, 2.3)]

tray = s3d.extrude("Tray", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL, r=CORNER_RADIUS - WALL), HEIGHT), z=WALL)
s3d.cut(tray, cavity)
s3d.hole(tray, HOLE_DIAMETER, on=HOLE_POSITION)
s3d.join(tray, s3d.at(s3d.extrude("Supreme", s3d.text("Supreme", 12.0), 2.5), x=LETTER_POSITIONS[0][0], y=LETTER_POSITIONS[0][1], z=LETTER_POSITIONS[0][2]))
s3d.join(tray, s3d.at(s3d.extrude("CV", s3d.text("CV", 4.5), 1.5), x=LETTER_POSITIONS[1][0], y=LETTER_POSITIONS[1][1], z=LETTER_POSITIONS[1][2]))
s3d.join(tray, s3d.at(s3d.extrude("2017", s3d.text("2017", 4.5), 1.0), x=LETTER_POSITIONS[2][0], y=LETTER_POSITIONS[2][1], z=LETTER_POSITIONS[2][2]))