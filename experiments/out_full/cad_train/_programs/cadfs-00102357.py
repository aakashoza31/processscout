import sand3d as s3d

PLATE_LENGTH = 100.0
PLATE_WIDTH = 29.97
PLATE_THICKNESS = 2.0
RELIEF_HEIGHT = 1.0
EDGE_RADIUS = 0.7
TEXT_SIZE = 8.0
TEXT_DEPTH = RELIEF_HEIGHT + 0.15
TEXT_OVERLAP = 0.15
LETTER_CENTER_X = -4.95
LETTER_CENTER_Y = 1.48
EMBLEM_X = 30.05
EMBLEM_Y = 1.63
EMBLEM_WIDTH = 9.0
EMBLEM_HEIGHT = 8.0
EMBLEM_DEPTH = RELIEF_HEIGHT + 0.15

plate = s3d.box("Plaque", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.fillet(plate, EDGE_RADIUS, edges="all")
lettering = s3d.extrude("Raised lettering", s3d.text("DÜSSELDORF", TEXT_SIZE), TEXT_DEPTH)
lettering = s3d.at(lettering, x=LETTER_CENTER_X, y=LETTER_CENTER_Y, z=PLATE_THICKNESS - TEXT_OVERLAP)
s3d.join(plate, lettering)
emblem_profile = s3d.poly([(-EMBLEM_WIDTH / 2, -EMBLEM_HEIGHT / 2), (EMBLEM_WIDTH / 2, -EMBLEM_HEIGHT / 2), (EMBLEM_WIDTH * 0.30, EMBLEM_HEIGHT / 2), (0, EMBLEM_HEIGHT * 0.18), (-EMBLEM_WIDTH * 0.30, EMBLEM_HEIGHT / 2)])
emblem = s3d.extrude("Raised emblem", emblem_profile, EMBLEM_DEPTH)
emblem = s3d.at(emblem, x=EMBLEM_X, y=EMBLEM_Y, z=PLATE_THICKNESS - TEXT_OVERLAP)
s3d.join(plate, emblem)
