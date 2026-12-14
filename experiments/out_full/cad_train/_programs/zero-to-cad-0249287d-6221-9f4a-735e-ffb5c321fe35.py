import sand3d as s3d

BASE_RADIUS = 30.0
KNURL_HEIGHT = 20.0
KNURL_DEPTH = 2.0
KNURL_COUNT = 24
KNOB_DOME_HEIGHT = 15.0
THREAD_RADIUS = 5.0
CHAMFER_DIST = 0.5

knob = s3d.cylinder("knob", 2 * BASE_RADIUS, KNURL_HEIGHT)
dome = s3d.at(s3d.sphere("dome", 2 * BASE_RADIUS), z=KNURL_HEIGHT - BASE_RADIUS)
limit = s3d.at(s3d.box("dome_limit", 2 * BASE_RADIUS, 2 * BASE_RADIUS, KNOB_DOME_HEIGHT), z=KNURL_HEIGHT)
s3d.intersect(dome, limit)
s3d.join(knob, dome)
slots = s3d.at(s3d.box("knurl_slot", 2 * KNURL_DEPTH, KNURL_HEIGHT, 2 * KNURL_HEIGHT), on=s3d.ring(KNURL_COUNT, BASE_RADIUS))
s3d.cut(knob, slots)
s3d.hole(knob, 2 * THREAD_RADIUS)
s3d.chamfer(knob, CHAMFER_DIST, angle=80.0)
