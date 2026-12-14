import sand3d as s3d
INNER_RADIUS = 17.0
LOWER_RADIUS = 19.0
UPPER_RADIUS = 25.0
BODY_LOWER_HEIGHT = 16.0
UPPER_HEIGHT = 15.0
TOTAL_HEIGHT = BODY_LOWER_HEIGHT + UPPER_HEIGHT
CAP_THICKNESS = TOTAL_HEIGHT - 28.0
TOP_ROUND = 5.0
BOTTOM_ROUND = 1.0
SLOT_COUNT = 6
SLOT_WIDTH = 4.5
SLOT_DEPTH = 8.0
SLOT_HEIGHT = 20.5
SLOT_TOP_HEIGHT = 25.0
body = s3d.cylinder("lower_body", LOWER_RADIUS * 2, BODY_LOWER_HEIGHT)
s3d.join(body, s3d.at(s3d.cylinder("upper_body", UPPER_RADIUS * 2, UPPER_HEIGHT), z=BODY_LOWER_HEIGHT))
s3d.cut(body, s3d.cylinder("cavity", INNER_RADIUS * 2, TOTAL_HEIGHT - CAP_THICKNESS))
front_notch = s3d.at(s3d.box("front_notch", SLOT_WIDTH * 2, UPPER_RADIUS + LOWER_RADIUS, SLOT_TOP_HEIGHT), y=-(UPPER_RADIUS + LOWER_RADIUS) / 2)
s3d.cut(body, front_notch)
slot = s3d.box("vent_slot", SLOT_WIDTH, SLOT_DEPTH, SLOT_HEIGHT)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, (LOWER_RADIUS + INNER_RADIUS)/2, start=30))
s3d.cut(body, slots)
s3d.chamfer(body, BOTTOM_ROUND, edges="all", angle=25)
s3d.chamfer(body, TOP_ROUND, edges="top", angle=50)
