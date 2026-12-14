import sand3d as s3d

OUTER_DIAMETER = 70
INNER_DIAMETER = 45
HEIGHT = 20
SHOULDER = 10
RIB_COUNT = 12

profile = [(OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, HEIGHT), (INNER_DIAMETER / 2 + SHOULDER, HEIGHT)]
step = HEIGHT / RIB_COUNT
for index in range(RIB_COUNT):
    top = HEIGHT - (2 * index + 1) * step / 2
    bottom = HEIGHT - (index + 1) * step
    profile.extend([(INNER_DIAMETER / 2 + SHOULDER, top), (INNER_DIAMETER / 2, bottom)])

part = s3d.revolve("result", profile)