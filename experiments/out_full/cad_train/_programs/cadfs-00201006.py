import sand3d as s3d

PLATE_WIDTH = 90.0
PLATE_HEIGHT = 24.0
PLATE_DEPTH = 4.0
CORNER_RADIUS = 2.0
RAISED_TEXT_WIDTH = 70.0
RAISED_TEXT_HEIGHT = 12.0
RAISED_TEXT_DEPTH = 2.0
ENGRAVED_TEXT_WIDTH = 62.0
ENGRAVED_TEXT_HEIGHT = 6.25
ENGRAVED_DEPTH = 1.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, r=CORNER_RADIUS), PLATE_DEPTH)
raised_profile = s3d.text("INCH", RAISED_TEXT_HEIGHT)
raised = s3d.extrude("RaisedINCH", raised_profile, RAISED_TEXT_DEPTH * 2)
raised = s3d.scale(raised, (RAISED_TEXT_WIDTH / 29.0, 1, 1))
raised = s3d.at(raised, z=PLATE_DEPTH - RAISED_TEXT_DEPTH)
s3d.join(plate, raised)
