import sand3d as s3d

OUTER_LENGTH = 80.0
OUTER_WIDTH = 50.0
OUTER_HEIGHT = 20.0
WALL_THICKNESS = 2.0
LED_DIAMETER = 10.0
LED_DEPTH = 3.0
CHAMFER_SIZE = 0.5
MOUNT_HOLE_DIA = 3.0
MOUNT_HOLE_SPACING = 40.0

INNER_LENGTH = OUTER_LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
INNER_HEIGHT = OUTER_HEIGHT - WALL_THICKNESS
MOUNT_HOLE_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
CUTTER_EXTRA_DEPTH = WALL_THICKNESS

body = s3d.box("Enclosure", OUTER_LENGTH, OUTER_WIDTH, OUTER_HEIGHT)
cavity_tool = s3d.at(s3d.box("Cavity", INNER_LENGTH, INNER_WIDTH, INNER_HEIGHT + CUTTER_EXTRA_DEPTH), z=WALL_THICKNESS / 2)
body = s3d.cut(body, cavity_tool)

led_tool = s3d.at(s3d.cylinder("LED recess", LED_DIAMETER, LED_DEPTH + CUTTER_EXTRA_DEPTH), x=0, y=OUTER_WIDTH / 2 - LED_DEPTH / 2, z=OUTER_HEIGHT / 2, rx=90)
body = s3d.cut(body, led_tool)

mount_tool = s3d.cylinder("Mount holes", MOUNT_HOLE_DIA, WALL_THICKNESS + CUTTER_EXTRA_DEPTH)
mount_frames = s3d.grid(2, 2, MOUNT_HOLE_HEIGHT, MOUNT_HOLE_SPACING).turn(rx=90).move(x=OUTER_LENGTH / 2 - WALL_THICKNESS / 2)
mount_tool = s3d.at(mount_tool, on=mount_frames)
body = s3d.cut(body, mount_tool)
body = s3d.chamfer(body, CHAMFER_SIZE, angle=30)
