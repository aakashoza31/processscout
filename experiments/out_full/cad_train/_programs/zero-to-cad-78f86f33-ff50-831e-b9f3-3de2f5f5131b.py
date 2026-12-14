import sand3d as s3d

STEM_HEIGHT = 80.0
STEM_RADIUS = 10.0
KNURL_HEIGHT = 8.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.5
KNURL_COUNT = 12
CHAMFER_DISTANCE = 1.0

stem = s3d.cylinder("stem", STEM_RADIUS * 2, STEM_HEIGHT)
knurl = s3d.box("knurl", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT)
knurls = s3d.at(knurl, on=s3d.ring(KNURL_COUNT, STEM_RADIUS + KNURL_WIDTH / 4), z=STEM_HEIGHT - KNURL_HEIGHT)
s3d.join(stem, knurls)
s3d.chamfer(stem, CHAMFER_DISTANCE, edges="top")