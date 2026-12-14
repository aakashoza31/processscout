import sand3d as s3d

KNOB_DIAMETER = 70.0
KNOB_HEIGHT = 30.0
WALL_THICKNESS = 3.0
MOUNT_HOLE_DIAMETER = 8.0
CHAMFER_DISTANCE = 1.0
GROOVE_WIDTH = 6.0
GROOVE_HEIGHT = 8.0

knob = s3d.cylinder("knob", KNOB_DIAMETER, KNOB_HEIGHT)
interior = s3d.at(s3d.cylinder("interior", KNOB_DIAMETER - 2 * WALL_THICKNESS, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(knob, interior)
s3d.hole(knob, MOUNT_HOLE_DIAMETER)
s3d.chamfer(knob, CHAMFER_DISTANCE, angle=30)
