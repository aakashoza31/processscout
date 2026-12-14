import sand3d as s3d
KNOB_RADIUS = 20.0
KNOB_HEIGHT = 30.0
RIB_COUNT = 12
RIB_WIDTH = 2.0
RIB_HEIGHT = 5.0
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0), x=KNOB_RADIUS - RIB_WIDTH / 2, z=KNOB_HEIGHT)
knob = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
s3d.join(knob, ribs)