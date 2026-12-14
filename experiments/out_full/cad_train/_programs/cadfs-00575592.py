import sand3d as s3d

LENGTH = 1050
WIDTH = 500
HEIGHT = 750
CUT_OFFSET = 25
LONG_OPENING_START = 54.96
LONG_OPENING_END = 680.59
LONG_OPENING_HEIGHT = 585.84
SHORT_OPENING_START = 74.21
SHORT_OPENING_END = 430.37
SHORT_OPENING_HEIGHT = 580.15

body = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
long_length = LONG_OPENING_END - LONG_OPENING_START
long_center_x = (LENGTH / 2) - (LONG_OPENING_START + LONG_OPENING_END) / 2
long_opening = s3d.at(s3d.box("Long-side opening", long_length, WIDTH + 2 * CUT_OFFSET, LONG_OPENING_HEIGHT), x=long_center_x)
s3d.cut(body, long_opening)
short_length = SHORT_OPENING_END - SHORT_OPENING_START
short_center_y = (SHORT_OPENING_START + SHORT_OPENING_END) / 2 - WIDTH / 2
short_opening = s3d.at(s3d.box("Adjacent-side opening", LENGTH + 2 * CUT_OFFSET, short_length, SHORT_OPENING_HEIGHT), y=short_center_y)
s3d.cut(body, short_opening)