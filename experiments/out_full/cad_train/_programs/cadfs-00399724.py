import sand3d as s3d

BAR_WIDTH = 38.1
BAR_HEIGHT = 88.9
BAR_LENGTH = 723.9
HOLE_END_OFFSET = 342.9
HOLE_HEIGHT_OFFSET = 19.05
HOLE_RADIUS = 4.7625
HOLE_COUNT_ALONG_LENGTH = 2
HOLE_COUNT_ACROSS_HEIGHT = 2

bar = s3d.box("Bar", BAR_WIDTH, BAR_LENGTH, BAR_HEIGHT)
hole_frames = [
    s3d.Frame((0, -HOLE_END_OFFSET, BAR_HEIGHT / 2 - HOLE_HEIGHT_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, -HOLE_END_OFFSET, BAR_HEIGHT / 2 + HOLE_HEIGHT_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, HOLE_END_OFFSET, BAR_HEIGHT / 2 - HOLE_HEIGHT_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)),
    s3d.Frame((0, HOLE_END_OFFSET, BAR_HEIGHT / 2 + HOLE_HEIGHT_OFFSET), normal=(1, 0, 0), up=(0, 0, 1)),
]
s3d.hole(bar, HOLE_RADIUS * 2, on=hole_frames)