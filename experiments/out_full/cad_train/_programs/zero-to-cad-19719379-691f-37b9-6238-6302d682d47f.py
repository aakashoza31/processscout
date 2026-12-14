import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 40.0
SHEET_THICKNESS = 4.0
BASE_FILLET_RADIUS = 2.0
CLIP_WALL_THICKNESS = 4.0
CLIP_HEIGHT = 12.0
CLIP_LENGTH = 30.0
BEND_RADIUS = 10.0
CLIP_FILLET_RADIUS = 1.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = 6.0
PIN_DIAMETER = 6.0
PIN_LENGTH = 20.0
PIN_OFFSET_Y = 5.0

base = s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH, r=BASE_FILLET_RADIUS), SHEET_THICKNESS)
hole_y = BASE_WIDTH / 2 - PIN_OFFSET_Y
s3d.hole(base, PIN_DIAMETER, on=(0, hole_y))
profile = s3d.poly([(0, 0), (0, CLIP_HEIGHT), s3d.arc(center=(CLIP_HEIGHT + BEND_RADIUS, CLIP_HEIGHT), r=BEND_RADIUS, start=180, end=90), (CLIP_LENGTH, CLIP_HEIGHT + BEND_RADIUS)])
clip = s3d.extrude("clip", profile, SHEET_THICKNESS)
clip = s3d.at(clip, y=-BASE_WIDTH / 2 + CLIP_WALL_THICKNESS / 2, z=SHEET_THICKNESS / 2)
s3d.fillet(clip, CLIP_FILLET_RADIUS, edges="top")
pin = s3d.cylinder("pin", PIN_DIAMETER, PIN_LENGTH)
pin = s3d.at(pin, y=hole_y)
s3d.join(base, clip, pin)