import sand3d as s3d
PLATE_WIDTH = 1270
PLATE_HEIGHT = 203.2
PLATE_THICKNESS = 25.4
LETTER_HEIGHT = 165.1
plate = s3d.box("Plaque", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
letters = s3d.extrude("Cutout lettering", s3d.text("onshape", LETTER_HEIGHT), PLATE_THICKNESS / 2)
s3d.at(letters, x=0, y=0, z=0)
s3d.cut(plate, letters)