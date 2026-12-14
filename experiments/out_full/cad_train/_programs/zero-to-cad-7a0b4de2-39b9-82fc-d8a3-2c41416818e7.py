import sand3d as s3d

SQUARE_SIDE = 60
COVER_HEIGHT = 80
ROUND_DIAMETER = 50

base_profile = s3d.rect(SQUARE_SIDE, SQUARE_SIDE)
top_profile = s3d.at(s3d.circle(ROUND_DIAMETER), z=COVER_HEIGHT)
cover = s3d.loft("Loft", base_profile, top_profile)
