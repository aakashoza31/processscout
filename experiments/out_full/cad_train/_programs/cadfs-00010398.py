import sand3d as s3d

LENGTH = 100
SHORT_HEIGHT = 20
TOP_START = 25
FULL_HEIGHT = 50
DEPTH = 50

s3d.extrude("ExtrudedProfile", s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, SHORT_HEIGHT), (TOP_START, FULL_HEIGHT), (0, FULL_HEIGHT)]), DEPTH)