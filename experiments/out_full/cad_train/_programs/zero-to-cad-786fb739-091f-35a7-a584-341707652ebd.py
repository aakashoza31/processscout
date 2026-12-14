import sand3d as s3d

BASE_HEX_RADIUS = 30
HEIGHT = 80
TOP_CIRCLE_RADIUS = 15

shape = s3d.cylinder("lofted_hex_to_circle", TOP_CIRCLE_RADIUS * 2, HEIGHT)