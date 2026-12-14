import sand3d as s3d

MAIN_RADIUS = 5.08
INNER_RADIUS = 3.175
RIB_RADIUS = 0.381
MAIN_HEIGHT = 8.89
TOP_HEIGHT = 3.81
RIB_COUNT = 24
RIB_PITCH_RADIUS = MAIN_RADIUS

body = s3d.cylinder("Body", MAIN_RADIUS * 2, MAIN_HEIGHT)
rib = s3d.cylinder("Rib", RIB_RADIUS * 2, MAIN_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, RIB_PITCH_RADIUS))
s3d.join(body, ribs)
top = s3d.at(s3d.cylinder("Top", MAIN_RADIUS * 2, TOP_HEIGHT), z=MAIN_HEIGHT)
s3d.join(body, top)