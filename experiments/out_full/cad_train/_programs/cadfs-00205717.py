import sand3d as s3d

SIDE = 41
BODY_DEPTH = 47
HOLE_OFFSET = 5
HOLE_RADIUS = 1.25
HOLE_DEPTH = 25
PLATFORM_RADIUS = 11
PLATFORM_HEIGHT = 2
STEM_RADIUS = 2.25
STEM_HEIGHT = 21
KNOB_RADIUS = 8
KNOB_HEIGHT = 7

body = s3d.box("Body", SIDE, SIDE, BODY_DEPTH)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.grid(2, 2, SIDE - 2 * HOLE_OFFSET).move(y=0))
platform = s3d.cylinder("Platform", 2 * PLATFORM_RADIUS, PLATFORM_HEIGHT)
platform = s3d.at(platform, z=BODY_DEPTH)
stem = s3d.cylinder("Stem", 2 * STEM_RADIUS, STEM_HEIGHT)
stem = s3d.at(stem, z=BODY_DEPTH + PLATFORM_HEIGHT)
knob = s3d.cylinder("Knob", 2 * KNOB_RADIUS, KNOB_HEIGHT)
knob = s3d.at(knob, z=BODY_DEPTH + PLATFORM_HEIGHT + STEM_HEIGHT - KNOB_HEIGHT)
s3d.join(body, platform, stem, knob)