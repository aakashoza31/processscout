import sand3d as s3d

PROFILE_LENGTH = 277.8125
PROFILE_WIDTH = 15.875
EXTRUSION_DEPTH = 599.2876
EXTRUSION_OFFSET = 25.4

plate = s3d.extrude("ParametricRoundedPlate", s3d.poly([(0, 0), (-PROFILE_LENGTH, 0), s3d.arc(center=(-PROFILE_LENGTH, -PROFILE_WIDTH / 2), r=PROFILE_WIDTH / 2, start=90, end=270), (0, -PROFILE_WIDTH)]), EXTRUSION_DEPTH, both=True)
plate = s3d.transform(plate, x=(PROFILE_LENGTH + PROFILE_WIDTH / 2) / 2, y=0, z=PROFILE_WIDTH, rx=90)