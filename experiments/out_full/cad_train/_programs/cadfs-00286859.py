import sand3d as s3d

BASE_WIDTH = 25.4
BASE_HEIGHT = 25.4
BASE_DEPTH = 12.7
PEG_DEPTH = 17.018

# Peg centres and radii in millimetres, rounded to 0.01 from the sketch.
PEG_CENTRES_AND_RADII = [
    (8.53, 8.43, 3.79),
    (-8.37, -8.30, 3.89),
    (-8.37, 8.43, 3.86),
    (8.53, -8.41, 3.83),
]

base = s3d.box("Part", BASE_WIDTH, BASE_HEIGHT, BASE_DEPTH)
peg_a = s3d.at(s3d.cylinder("Peg A", 2 * PEG_CENTRES_AND_RADII[0][2], PEG_DEPTH), x=PEG_CENTRES_AND_RADII[0][0], y=PEG_CENTRES_AND_RADII[0][1])
peg_b = s3d.at(s3d.cylinder("Peg B", 2 * PEG_CENTRES_AND_RADII[1][2], PEG_DEPTH), x=PEG_CENTRES_AND_RADII[1][0], y=PEG_CENTRES_AND_RADII[1][1])
peg_c = s3d.at(s3d.cylinder("Peg C", 2 * PEG_CENTRES_AND_RADII[2][2], PEG_DEPTH), x=PEG_CENTRES_AND_RADII[2][0], y=PEG_CENTRES_AND_RADII[2][1])
peg_d = s3d.at(s3d.cylinder("Peg D", 2 * PEG_CENTRES_AND_RADII[3][2], PEG_DEPTH), x=PEG_CENTRES_AND_RADII[3][0], y=PEG_CENTRES_AND_RADII[3][1])
s3d.join(base, peg_a, peg_b, peg_c, peg_d)