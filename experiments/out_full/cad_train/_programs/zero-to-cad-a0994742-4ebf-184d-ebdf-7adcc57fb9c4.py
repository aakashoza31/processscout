import sand3d as s3d

KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 2.0
KNURL_WIDTH = 2.0
KNURL_DEPTH = 1.0
KNURL_COUNT = 24
KEYWAY_WIDTH = 12.0
KEYWAY_HEIGHT = 15.0
KEYWAY_DEPTH = 5.0
THREAD_INSERT_DIAMETER = 12.0
THREAD_INSERT_LENGTH = 12.0
CHAMFER_SIZE = 0.8

body = s3d.cylinder("Knob", KNOB_DIAMETER, KNOB_HEIGHT)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)
inner_cavity = s3d.at(s3d.cylinder("Interior cavity", KNOB_DIAMETER - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, inner_cavity)
knurl_cutter = s3d.at(s3d.box("Knurl cutter", KNURL_DEPTH, KNURL_WIDTH, KNOB_HEIGHT), z=-WALL_THICKNESS)
s3d.cut(body, s3d.at(knurl_cutter, on=s3d.ring(KNURL_COUNT, KNOB_DIAMETER / 2 - WALL_THICKNESS - KNURL_DEPTH / 2)))
keyway = s3d.at(s3d.box("Keyway cutter", KEYWAY_WIDTH, KEYWAY_HEIGHT, KEYWAY_DEPTH + WALL_THICKNESS), y=KNOB_HEIGHT / 2 - KEYWAY_HEIGHT / 2, z=KNOB_HEIGHT - (KEYWAY_DEPTH + WALL_THICKNESS))
s3d.cut(body, keyway)
insert = s3d.at(s3d.cylinder("Insert cavity", THREAD_INSERT_DIAMETER, THREAD_INSERT_LENGTH + WALL_THICKNESS), z=KNOB_HEIGHT - (THREAD_INSERT_LENGTH + WALL_THICKNESS))
s3d.cut(body, insert)