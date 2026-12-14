import sand3d as s3d
PLATE_LENGTH = 85.725
PLATE_WIDTH = 53.975
PLATE_THICKNESS = 3.175
CORNER_RADIUS = 3.175
TEXT_HEIGHT = 15.0
plate = s3d.extrude("plate", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, r=CORNER_RADIUS), PLATE_THICKNESS)
lettering = s3d.extrude("lettering", s3d.text("NIÑAS", TEXT_HEIGHT), PLATE_THICKNESS * 3, both=True)
s3d.at(lettering, z=PLATE_THICKNESS / 2)
s3d.cut(plate, lettering)