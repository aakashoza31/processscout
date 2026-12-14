import sand3d as s3d
import math

OUTER_RADIUS = 30.0
MAIN_BODY_HEIGHT = 40.0
BUTTON_RADIUS = 12.0
BUTTON_HEIGHT = 8.0
CHAMFER_DISTANCE = 1.0
KNURL_COUNT = 12
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_HEIGHT = 6.0
KNURL_Z = MAIN_BODY_HEIGHT - 12.0

body = s3d.cylinder("body", OUTER_RADIUS * 2, MAIN_BODY_HEIGHT)
button = s3d.at(s3d.cylinder("button", BUTTON_RADIUS * 2, BUTTON_HEIGHT), z=MAIN_BODY_HEIGHT)
s3d.chamfer(button, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.join(body, button)
rib = s3d.at(s3d.box("knurl", KNURL_WIDTH, KNURL_DEPTH, KNURL_HEIGHT), z=KNURL_Z)
ribs = s3d.at(rib, on=s3d.ring(KNURL_COUNT, OUTER_RADIUS))
s3d.join(body, ribs)