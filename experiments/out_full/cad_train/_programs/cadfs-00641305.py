import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 50.0
PLATE_THICKNESS = 3.0
TEXT_HEIGHT = 13.9
TEXT_RAISE = 2.0
TEXT_OVERLAP = 0.01

plate = s3d.box("Nameplate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
lettering = s3d.extrude("Raised lettering", s3d.text("Go Home!", TEXT_HEIGHT), TEXT_RAISE, both=True)
lettering = s3d.at(lettering, z=PLATE_THICKNESS - TEXT_OVERLAP)
s3d.join(plate, lettering)