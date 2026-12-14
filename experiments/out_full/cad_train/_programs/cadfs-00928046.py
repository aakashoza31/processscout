import sand3d as s3d

BODY_RADIUS = 27.0
EAR_OFFSET = 29.0
EAR_RADIUS = 5.0
HOLE_RADIUS = 1.5
POCKET_RADIUS = 22.0
BASE_Z = 25.0
PLATE_THICKNESS = 7.0
POCKET_DEPTH = 5.5
EAR_COUNT = 2

plate = s3d.cylinder("plate", BODY_RADIUS * 2, PLATE_THICKNESS)
ears = s3d.at(s3d.cylinder("ears", EAR_RADIUS * 2, PLATE_THICKNESS), on=s3d.grid(EAR_COUNT, 1, EAR_OFFSET * 2))
s3d.join(plate, ears)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(EAR_COUNT, 1, EAR_OFFSET * 2))
s3d.pocket(plate, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=plate.face("top"))