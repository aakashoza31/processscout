import sand3d as s3d

BASE_LENGTH = 80
BASE_WIDTH = 50
BASE_THICKNESS = 6
CROSS_SECTION_WIDTH = 12
CROSS_SECTION_HEIGHT = 8
SWEEP_RADIUS = 30
MOUNT_LENGTH = 30
MOUNT_THICKNESS = 6
HOLE_DIAMETER = 5
HOLE_SPACING_X = 15
HOLE_SPACING_Y = 20
NUM_HOLES_X = 2
NUM_HOLES_Y = 2
FILLET_RADIUS = 2
CHAMFER_DISTANCE = 1
RIB_HEIGHT = 3
RIB_WIDTH = 6
RIB_SPACING = 20

base = s3d.at(s3d.extrude("base", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS), x=-10, y=-3)
s3d.chamfer(base, CHAMFER_DISTANCE, angle=10)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_WIDTH, RIB_HEIGHT), on=s3d.grid(3, 1, RIB_SPACING).move(x=-22, y=-3), z=BASE_THICKNESS)
s3d.join(base, ribs)
mount = s3d.at(s3d.box("mount", MOUNT_LENGTH, BASE_WIDTH, MOUNT_THICKNESS), x=35, y=-3, z=30)
s3d.fillet(mount, FILLET_RADIUS, edges="top")
brace_path = s3d.spline([(-10, 0, 6), (-2.5, 0, 16), (20, 0, 34.7)], tangents=((1, 0, 0.5), (1, 0, 1)))
brace = s3d.at(s3d.sweep("brace", s3d.rect(CROSS_SECTION_HEIGHT, CROSS_SECTION_WIDTH), brace_path), y=22)
s3d.join(base, mount, brace)
s3d.hole(base, HOLE_DIAMETER, depth=24, on=s3d.grid(NUM_HOLES_X, NUM_HOLES_Y, HOLE_SPACING_X, HOLE_SPACING_Y).move(x=35, y=-3, z=30))