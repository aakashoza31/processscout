import sand3d as s3d

CORE_RADIUS = 5.0
GRIP_LENGTH = 20.0
KNURL_DEPTH = 1.0
KNURL_COUNT = 12

core = s3d.cylinder("Grip", CORE_RADIUS * 2, GRIP_LENGTH)
knurls = s3d.at(
    s3d.cylinder("knurl", KNURL_DEPTH * 2, GRIP_LENGTH),
    on=s3d.ring(KNURL_COUNT, CORE_RADIUS + KNURL_DEPTH / 2),
)
s3d.join(core, knurls)