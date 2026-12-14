import sand3d as s3d
BOTTOM_RADIUS = 41.35
TOP_RADIUS = 31.0
HEIGHT = 37.0
SEGMENT_COUNT = 128

solid = s3d.cone("RevolvedSolid", BOTTOM_RADIUS * 2, HEIGHT, d2=TOP_RADIUS * 2)
