import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
OUTER_HEIGHT = 30.0
WALL_THICKNESS = 2.0
SENSOR_POCKET_WIDTH = 12.0
SENSOR_POCKET_HEIGHT = 6.0
SENSOR_POCKET_DEPTH = WALL_THICKNESS - 0.2
CHAMFER_SIZE = 0.3
RIB_HEIGHT = 4.0
RIB_THICKNESS = 1.5
RIB_SPACING = 15.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 10.0
CAVITY_DEPTH = ARM_WIDTH - 2 * WALL_THICKNESS
CAVITY_HEIGHT = OUTER_HEIGHT - 2 * WALL_THICKNESS
CAVITY_START_X = WALL_THICKNESS
CAVITY_END_X = ARM_LENGTH - WALL_THICKNESS
CAVITY_ARC_RADIUS = OUTER_HEIGHT / 2 - WALL_THICKNESS
RIB_COUNT = int(ARM_LENGTH // RIB_SPACING)
POCKET_CENTER_X = ARM_LENGTH / 2
POCKET_CENTER_Y = OUTER_HEIGHT / 2 - SENSOR_POCKET_HEIGHT / 2

body = s3d.extrude("Arm", s3d.poly([(-47.5, -15.75), (32.5, -15.75), s3d.arc(center=(32.5, -0.75), r=15, start=-90, end=90), (32.5, 14.25), (-47.5, 14.25)]), ARM_WIDTH)
cavity = s3d.extrude("Closed shell cavity", s3d.poly([(-45.5, -13.75), (30.5, -13.75), (32.5, -13.75), s3d.arc(center=(32.5, -0.75), r=CAVITY_ARC_RADIUS, start=-90, end=90), (30.5, 12.25), (-45.5, 12.25)]), CAVITY_DEPTH)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE, angle=1)
s3d.pocket(body, s3d.rect(SENSOR_POCKET_WIDTH, SENSOR_POCKET_HEIGHT), depth=SENSOR_POCKET_DEPTH, on=body.face("top").move(x=-7.5, y=-3.75))
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING).move(x=-7.5, y=15), z=8)
s3d.join(body, ribs)
s3d.hole(body, HOLE_DIAMETER, depth=ARM_WIDTH * 2, on=s3d.Frame(origin=(-27.5, 9.25, ARM_WIDTH / 2), normal=(1, 0, 0)))