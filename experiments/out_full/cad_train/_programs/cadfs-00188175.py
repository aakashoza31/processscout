import sand3d as s3d
STEM_RADIUS = 3.97
STEM_HEIGHT = 15.875
SHOULDER_RADIUS = 7.9375
TOP_HEIGHT = 19.84
ARC_RADIUS = 3.97
profile = s3d.poly([(0, 0), (STEM_RADIUS, 0), (STEM_RADIUS, STEM_HEIGHT), (SHOULDER_RADIUS, STEM_HEIGHT), s3d.arc(center=(STEM_RADIUS, STEM_HEIGHT), r=ARC_RADIUS, start=0, end=90), (0, TOP_HEIGHT)])
part = s3d.revolve("Revolved solid", profile)