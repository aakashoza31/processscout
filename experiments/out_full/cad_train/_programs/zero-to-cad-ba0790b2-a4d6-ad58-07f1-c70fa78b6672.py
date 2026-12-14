import sand3d as s3d

OUTER_DIAMETER = 60
KNOB_HEIGHT = 30
WALL_THICKNESS = 2
GRIP_WIDTH = 30
GRIP_HEIGHT = 15
GRIP_DEPTH = 2
HOLE_DIAMETER = 5
HOLE_SPACING = 20
CHAMFER_EDGE = 1
SLOT_LENGTH = 10
SLOT_WIDTH = 4

body = s3d.cylinder("Knob", OUTER_DIAMETER, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
grip = s3d.at(s3d.box("Grip cutter", GRIP_WIDTH, GRIP_HEIGHT, GRIP_DEPTH + 2 * WALL_THICKNESS), z=KNOB_HEIGHT - (GRIP_DEPTH + 2 * WALL_THICKNESS))
s3d.cut(body, grip)
s3d.hole(body, HOLE_DIAMETER, on=[(0, -HOLE_SPACING), (0, 0), (0, HOLE_SPACING)])
slot = s3d.at(s3d.box("Slot cutter", SLOT_LENGTH, SLOT_WIDTH, 5 * WALL_THICKNESS), x=OUTER_DIAMETER / 2, z=KNOB_HEIGHT / 2 - 5 * WALL_THICKNESS / 2)
s3d.cut(body, slot)
s3d.chamfer(body, CHAMFER_EDGE, angle=45)