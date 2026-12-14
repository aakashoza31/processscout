import sand3d as s3d

HALF_WIDTH = 44.45
WIDTH = 2.0 * HALF_WIDTH
DEPTH = 38.1
HOLE_RADIUS = 4.7625
HOLE_X = 9.525
HOLE_SPACING = 15.875
CORNER_RADIUS = 5.08
LETTER_HEIGHT = 1.27
WORD_SIZE = 19.05

body = s3d.extrude("Reese_Larsen_body", s3d.rect(WIDTH, WIDTH, r=CORNER_RADIUS), DEPTH)
s3d.hole(body, 2.0 * HOLE_RADIUS, on=s3d.grid(2, 5, 2.0 * HOLE_X, HOLE_SPACING))
s3d.fillet(body, CORNER_RADIUS, edges="top bottom")
reese = s3d.extrude("Reese_raised", s3d.text("Reese", WORD_SIZE), LETTER_HEIGHT)
s3d.at(reese, y=15.0, z=DEPTH)
larsen = s3d.extrude("Larsen_raised", s3d.text("Larsen", WORD_SIZE), LETTER_HEIGHT)
s3d.at(larsen, y=-7.0, z=DEPTH)
s3d.join(body, reese, larsen)
