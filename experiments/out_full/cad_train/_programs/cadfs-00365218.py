import sand3d as s3d

BODY_RADIUS = 7.1
BODY_DEPTH = 12.7
FLANGE_RADIUS = 10.75
EAR_OFFSET = 11.9
EAR_OUTER_RADIUS = 3.25
EAR_HOLE_RADIUS = 1.75
FLANGE_DEPTH = 0.5

body = s3d.cylinder("body", BODY_RADIUS * 2, BODY_DEPTH)
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_DEPTH)
ears = s3d.at(s3d.cylinder("ear", EAR_OUTER_RADIUS * 2, FLANGE_DEPTH), on=s3d.grid(2, 1, EAR_OFFSET * 2))
s3d.join(flange, ears)
s3d.hole(flange, EAR_HOLE_RADIUS * 2, depth=FLANGE_DEPTH, on=s3d.grid(2, 1, EAR_OFFSET * 2))
s3d.join(body, flange)