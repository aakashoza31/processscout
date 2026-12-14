import sand3d as s3d
BOTTOM_WIDTH = 1117
TOP_RIGHT_X = 807
HEIGHT = 455
THICKNESS = 25
plate = s3d.extrude("ExtrudedProfile", s3d.poly([(-BOTTOM_WIDTH / 2, 0), (BOTTOM_WIDTH / 2, 0), (TOP_RIGHT_X - BOTTOM_WIDTH / 2, HEIGHT), (-BOTTOM_WIDTH / 2, HEIGHT)]), THICKNESS)