import sand3d as s3d

WIDTH = 19.05
LENGTH = 33.528
BEVEL_WIDTH = 2.54
LETTER_DEPTH = 0.635
TEXT_HEIGHT = 3.4

block = s3d.box("Focus block", WIDTH, WIDTH, LENGTH)
s3d.chamfer(block, BEVEL_WIDTH, edges="all")
block = s3d.at(block, y=-LETTER_DEPTH / 2)
letters = s3d.extrude("Raised lettering", s3d.text('Laser\nFocus\nBlock\n1.32"', TEXT_HEIGHT), 2 * LETTER_DEPTH)
letters = s3d.at(letters, y=WIDTH / 2 + LETTER_DEPTH / 2, z=LENGTH / 2, rx=90)
s3d.join(block, letters)