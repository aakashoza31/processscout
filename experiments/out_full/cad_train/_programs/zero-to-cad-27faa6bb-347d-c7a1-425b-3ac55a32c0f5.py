import sand3d as s3d
BASE_SIDE = 80.0
MID_SIDE = 60.0
COVER_RADIUS = 30.0
BASE_HEIGHT = 20.0
MID_HEIGHT = 30.0
loft = s3d.loft("Loft", s3d.rect(BASE_SIDE, BASE_SIDE), s3d.at(s3d.rect(77.5, 77.5), z=5), s3d.at(s3d.rect(70, 70), z=10), s3d.at(s3d.rect(62.5, 62.5), z=15), s3d.at(s3d.rect(MID_SIDE, MID_SIDE), z=BASE_HEIGHT), s3d.at(s3d.superellipse(MID_SIDE, MID_SIDE, n=3), z=27.5), s3d.at(s3d.superellipse(MID_SIDE, MID_SIDE, n=2.5), z=35), s3d.at(s3d.superellipse(MID_SIDE, MID_SIDE, n=2.15), z=42.5), s3d.at(s3d.circle(COVER_RADIUS * 2), z=BASE_HEIGHT + MID_HEIGHT))