import sand3d as s3d

INNER_RADIUS = 1.0
MIDDLE_RADIUS = 2.0
BODY_RADIUS = 3.5
BODY_DEPTH = 25.0
PEG_DEPTH = 4.0
CAP_LENGTH = 1.5

BODY_LENGTH = 2 * BODY_DEPTH
OVERLAP = INNER_RADIUS / 100
body = s3d.at(s3d.cylinder("Main body", 2 * BODY_RADIUS, BODY_LENGTH), z=CAP_LENGTH + PEG_DEPTH - OVERLAP)
negative_peg = s3d.at(s3d.cylinder("End peg", 2 * INNER_RADIUS, PEG_DEPTH + OVERLAP), z=CAP_LENGTH - OVERLAP)
positive_peg = s3d.at(s3d.cylinder("End peg", 2 * INNER_RADIUS, PEG_DEPTH + OVERLAP), z=CAP_LENGTH + PEG_DEPTH + BODY_LENGTH - OVERLAP)
negative_cap = s3d.cylinder("End cap", 2 * MIDDLE_RADIUS, CAP_LENGTH + OVERLAP)
positive_cap = s3d.at(s3d.cylinder("End cap", 2 * MIDDLE_RADIUS, CAP_LENGTH), z=BODY_LENGTH + 2 * PEG_DEPTH + CAP_LENGTH)
body = s3d.join(body, negative_peg, positive_peg, negative_cap, positive_cap)
