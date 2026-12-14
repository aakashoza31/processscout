import sand3d as s3d

RADIUS = 25.42
BASE_DEPTH = 20.0
OFFSET_DISTANCE = 25.0
LETTER_DEPTH = 6.0
LETTER_SIZE = 8.0

base = s3d.at(s3d.cylinder("Circular base", RADIUS * 2, BASE_DEPTH), z=OFFSET_DISTANCE)
letter_profile = s3d.text("connor", LETTER_SIZE)
lettering = s3d.at(s3d.extrude("Raised lettering", letter_profile, LETTER_DEPTH), z=OFFSET_DISTANCE + BASE_DEPTH)
s3d.join(base, lettering)