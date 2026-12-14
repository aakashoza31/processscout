import sand3d as s3d
PLATE_WIDTH = 127.0
PLATE_DEPTH = PLATE_WIDTH
PLATE_THICKNESS = 19.05
CORNER_RADIUS = 12.7
POCKET_RADIUS = 38.862
POCKET_DEPTH = 12.7
HOLE_RADIUS = 12.7
HEX_SIDES = 6
plate = s3d.extrude("RoundedPlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_RADIUS), PLATE_THICKNESS)
pocket_profile = s3d.polygon(HEX_SIDES, 2 * POCKET_RADIUS)
s3d.pocket(plate, pocket_profile, depth=POCKET_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS)