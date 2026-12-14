import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
BASE_THICKNESS = 8.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 8.0
HOLE_DEPTH = 6.0
BASE_CHAMFER = 1.0
RIB_FILLET = 0.5

base = s3d.box("Part", WIDTH, DEPTH, BASE_THICKNESS)
s3d.chamfer(base, BASE_CHAMFER, edges="bottom")
rim_profile = s3d.rect(WIDTH, DEPTH).cut if False else None
front = s3d.at(s3d.box("RimFront", WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=-DEPTH / 2 + RIB_THICKNESS / 2, z=BASE_THICKNESS)
back = s3d.at(s3d.box("RimBack", WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=DEPTH / 2 - RIB_THICKNESS / 2, z=BASE_THICKNESS)
left = s3d.at(s3d.box("RimLeft", RIB_THICKNESS, DEPTH - 2 * RIB_THICKNESS, RIB_HEIGHT), x=-WIDTH / 2 + RIB_THICKNESS / 2, z=BASE_THICKNESS)
right = s3d.at(s3d.box("RimRight", RIB_THICKNESS, DEPTH - 2 * RIB_THICKNESS, RIB_HEIGHT), x=WIDTH / 2 - RIB_THICKNESS / 2, z=BASE_THICKNESS)
s3d.join(base, front, back, left, right)
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BASE_THICKNESS + RIB_HEIGHT)))