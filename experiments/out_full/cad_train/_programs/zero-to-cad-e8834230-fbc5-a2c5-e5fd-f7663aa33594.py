import sand3d as s3d
KNOB_BODY_RADIUS = 30.0
KNOB_BODY_HEIGHT = 20.0
SHAFT_RADIUS = 8.0
SHAFT_HEIGHT = 12.0
INDEX_MARKER_WIDTH = 6.0
INDEX_MARKER_HEIGHT = 12.0
INDEX_MARKER_DEPTH = 4.0
DETENT_RADIUS = 4.0
DETENT_DEPTH = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.4

body = s3d.cylinder("Knob", 2 * KNOB_BODY_RADIUS, KNOB_BODY_HEIGHT)
shaft = s3d.at(s3d.cylinder("Shaft", 2 * SHAFT_RADIUS, SHAFT_HEIGHT), z=-SHAFT_HEIGHT)
s3d.join(body, shaft)
s3d.hole(body, 2 * DETENT_RADIUS, depth=DETENT_DEPTH, on=body.face("top"))
s3d.fillet(body, FILLET_RADIUS, edges="all")
marker = s3d.extrude("Index marker", s3d.rect(INDEX_MARKER_WIDTH, INDEX_MARKER_HEIGHT), INDEX_MARKER_DEPTH)
marker = s3d.at(marker, y=KNOB_BODY_RADIUS + INDEX_MARKER_DEPTH / 2, z=KNOB_BODY_HEIGHT / 2)
s3d.chamfer(marker, CHAMFER_DISTANCE, edges="top")
s3d.join(body, marker)