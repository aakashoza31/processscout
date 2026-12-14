import sand3d as s3d
PLATE_LENGTH = 102.99
PLATE_WIDTH = 41.04
PLATE_THICKNESS = 3
TEXT_HEIGHT = 12
TEXT_DEPTH = 2
BASE_OFFSET = 25

plate = s3d.box("Cam_Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
text = s3d.at(s3d.extrude("Cam_Text", s3d.text("Cam", TEXT_HEIGHT), TEXT_DEPTH), z=PLATE_THICKNESS)
s3d.join(plate, text)