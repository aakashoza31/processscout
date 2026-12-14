import sand3d as s3d

OUTER_DIAMETER = 60.0
HEIGHT = 30.0
WALL_THICKNESS = 2.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 12.0
INNER_FILLET_RADIUS = 1.0
OUTER_CHAMFER = 0.5
MOUNT_HOLE_DIA = 5.0

body = s3d.cylinder("Knob", OUTER_DIAMETER, HEIGHT)
s3d.chamfer(body, OUTER_CHAMFER, edges="top", angle=30)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
slot = s3d.box("Keyway cutter", KEYWAY_DEPTH + WALL_THICKNESS, KEYWAY_WIDTH, HEIGHT * 0.6)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - KEYWAY_DEPTH / 2, z=HEIGHT * 0.2)
s3d.cut(body, slot)
s3d.hole(body, MOUNT_HOLE_DIA, depth=HEIGHT, on=(0, 0, 0))