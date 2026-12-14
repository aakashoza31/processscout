import sand3d as s3d

STRAIGHT_HALF_LENGTH = 25.4
END_RADIUS = 6.35
BASE_THICKNESS = 3.175
LETTER_HEIGHT = 1.5875
LETTER_SIZE = 6.09
OVERLAP = 0.01

base = s3d.extrude("Base", s3d.slot(2 * STRAIGHT_HALF_LENGTH + 2 * END_RADIUS, 2 * END_RADIUS), BASE_THICKNESS)
inscription = s3d.extrude("Inscription", s3d.text("@ DREWFAB", LETTER_SIZE), LETTER_HEIGHT)
s3d.at(inscription, z=BASE_THICKNESS - OVERLAP)
s3d.join(base, inscription)