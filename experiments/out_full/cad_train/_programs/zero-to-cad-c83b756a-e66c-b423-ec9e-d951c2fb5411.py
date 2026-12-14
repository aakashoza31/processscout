import sand3d as s3d

BASE_DIAMETER = 70.0
BASE_HEIGHT = 10.0
STEP1_DIAMETER = 50.0
STEP1_HEIGHT = 15.0
STEP2_DIAMETER = 30.0
STEP2_HEIGHT = 12.0
GROOVE_DEPTH = 2.0
GROOVE_WIDTH = 4.0
FILLET_RADIUS = 1.5
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 8.0
SLOT_DEPTH = 5.0

base_radius = BASE_DIAMETER / 2
step1_radius = STEP1_DIAMETER / 2
step2_radius = STEP2_DIAMETER / 2
total_height = BASE_HEIGHT + STEP1_HEIGHT + STEP2_HEIGHT
profile = s3d.poly([(0, 0), (base_radius-FILLET_RADIUS, 0), s3d.arc(center=(base_radius-FILLET_RADIUS, FILLET_RADIUS), r=FILLET_RADIUS, start=270, end=360), (base_radius, BASE_HEIGHT), (step1_radius, BASE_HEIGHT), (step1_radius, BASE_HEIGHT+STEP1_HEIGHT), (step2_radius, BASE_HEIGHT+STEP1_HEIGHT), (step2_radius, total_height), (0, total_height)])
body = s3d.revolve("SteppedBody", profile)
slot_cutter_height = total_height + BASE_HEIGHT + STEP1_HEIGHT + STEP2_HEIGHT
slot = s3d.box("top slot cutter", SLOT_WIDTH, SLOT_HEIGHT, slot_cutter_height)
slot = s3d.at(slot, z=(total_height - SLOT_DEPTH/2 - slot_cutter_height/2))
s3d.cut(body, slot)