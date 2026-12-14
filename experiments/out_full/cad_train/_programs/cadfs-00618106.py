import sand3d as s3d

HALF_WIDTH = 20
LOWER_EXTENT = 1300
UPPER_EXTENT = 1260
EXTRUDE_OFFSET = 25
EXTRUDE_DEPTH = 40

profile = s3d.poly([(HALF_WIDTH, 0), (HALF_WIDTH, 2 * LOWER_EXTENT), (-HALF_WIDTH, LOWER_EXTENT + UPPER_EXTENT), (-HALF_WIDTH, LOWER_EXTENT - UPPER_EXTENT)])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUDE_DEPTH, both=True)
part = s3d.transform(part, rx=90)
