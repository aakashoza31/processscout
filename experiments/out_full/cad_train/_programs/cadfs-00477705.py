import sand3d as s3d

PLATE_X_MIN = -15.7
PLATE_X_MAX = 15.67
PLATE_Y_TOP = 0.0
PLATE_Y_BOTTOM = -0.508
PLATE_THICKNESS = 0.508
PROFILE_DEPTH = 1.27
PROFILE_X_MIN = -15.74
PROFILE_X_MAX = 15.74
PROFILE_Y_MIN = -1.56
PROFILE_Y_MAX = 1.56
GLYPH_COUNT = 20

plate_width = PLATE_X_MAX - PLATE_X_MIN
plate_depth_y = PLATE_Y_TOP - PLATE_Y_BOTTOM
glyph_spacing = (PROFILE_X_MAX - PROFILE_X_MIN) / GLYPH_COUNT
glyph_width = glyph_spacing * 0.62
glyph_height = PROFILE_Y_MAX - PROFILE_Y_MIN
glyph_y_center = (PROFILE_Y_MIN + PROFILE_Y_MAX) / 2
plate = s3d.at(s3d.box("connected profile plate", plate_width, plate_depth_y, PLATE_THICKNESS), x=(PLATE_X_MIN + PLATE_X_MAX) / 2, y=(PLATE_Y_TOP + PLATE_Y_BOTTOM) / 2)
bars = s3d.at(s3d.box("raised bars", glyph_width, glyph_height, PROFILE_DEPTH), y=glyph_y_center, on=s3d.grid(GLYPH_COUNT, 1, glyph_spacing, 0))
s3d.join(plate, bars)