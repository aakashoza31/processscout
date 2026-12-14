import sand3d as s3d

LENGTH = 55.0
WIDTH = 17.0
HEIGHT = 8.0
CORNER_RADIUS = 1.0
TEXT_DEPTH = 0.55
TEXT_SIZE = 4.2

bar = s3d.extrude("RoundedBar", s3d.rect(LENGTH, WIDTH, r=CORNER_RADIUS), HEIGHT)
letters = s3d.extrude("Engraving", s3d.text("SHAD UBC '17", TEXT_SIZE), TEXT_DEPTH)
letters = s3d.at(letters, z=HEIGHT - TEXT_DEPTH)
s3d.cut(bar, letters)