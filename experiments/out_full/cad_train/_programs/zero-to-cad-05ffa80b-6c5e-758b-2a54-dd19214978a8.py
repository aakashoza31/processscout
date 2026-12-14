import sand3d as s3d

OUTER_RADIUS = 40.0
COVER_THICKNESS = 8.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_COUNT = 6

cover = s3d.cylinder("Cover", 2 * OUTER_RADIUS, COVER_THICKNESS)
rib = s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, OUTER_RADIUS - RIB_WIDTH / 2), z=-RIB_HEIGHT)
s3d.join(cover, ribs)