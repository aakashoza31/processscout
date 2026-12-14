import sand3d as s3d

KNOB_RADIUS = 20.0
KNOB_HEIGHT = 15.0
TAPER_HEIGHT = 3.0
TOP_FILLET_RADIUS = 2.0
TEXTURE_DEPTH = 1.0
TEXTURE_WIDTH = 2.0
RIB_HEIGHT = KNOB_HEIGHT - 2.0
RIB_OFFSET = 1.0
RIB_COUNT = 12
BORE_DIAMETER = 6.0
CHAMFER_DISTANCE = 0.5

body = s3d.cylinder("knob", 2 * KNOB_RADIUS, KNOB_HEIGHT - TAPER_HEIGHT)
taper = s3d.at(s3d.cone("taper", 2 * KNOB_RADIUS, TAPER_HEIGHT, d2=2 * KNOB_RADIUS * 0.9), z=KNOB_HEIGHT - TAPER_HEIGHT)
body = s3d.join(body, taper)
rib = s3d.at(s3d.box("rib", TEXTURE_DEPTH, RIB_HEIGHT, RIB_HEIGHT), x=KNOB_RADIUS - TEXTURE_DEPTH / 2, y=0, z=RIB_OFFSET)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
body = s3d.join(body, ribs)
s3d.hole(body, BORE_DIAMETER)
s3d.fillet(body, TOP_FILLET_RADIUS, edges="top")
s3d.chamfer(body, CHAMFER_DISTANCE, edges="bottom")