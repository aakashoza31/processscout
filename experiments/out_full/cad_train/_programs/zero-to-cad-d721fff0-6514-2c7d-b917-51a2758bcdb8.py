import sand3d as s3d

OUTER_RADIUS = 30
HEIGHT = 80
KNURL_RADIUS = 1
KNURL_HEIGHT = 2
CENTER_RADIUS = OUTER_RADIUS + KNURL_HEIGHT / 2 - KNURL_RADIUS / 2

body = s3d.cylinder("Body", OUTER_RADIUS * 2, HEIGHT)
knurls = s3d.at(s3d.cylinder("Knurl", KNURL_RADIUS * 2, KNURL_HEIGHT), on=s3d.ring(12, CENTER_RADIUS))
s3d.join(body, knurls)