import sand3d as s3d

WIDTH = 60
HEIGHT = 40
LENGTH = 80
WALL_THICKNESS = 4
FILLET_RADIUS = 2
CUTOUT_WIDTH = 12
CUTOUT_DEPTH = WALL_THICKNESS * 2
CUTOUT_SPACING = 20
CUTOUT_MARGIN = 20
CHAMFER_DISTANCE = 0.5
RIB_WIDTH = 20
RIB_HEIGHT = WALL_THICKNESS * 0.8
RIB_THICKNESS = WALL_THICKNESS * 0.5

outer = s3d.extrude("Enclosure", s3d.rect(WIDTH, HEIGHT, r=FILLET_RADIUS), LENGTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, r=0.01), LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
openings = s3d.at(s3d.box("Opening", CUTOUT_WIDTH, CUTOUT_DEPTH + WALL_THICKNESS, CUTOUT_DEPTH), y=HEIGHT / 2 - (CUTOUT_DEPTH + WALL_THICKNESS) / 2 + WALL_THICKNESS / 2, z=LENGTH / 2)
opening_frames = [s3d.Frame((0, 0, -CUTOUT_SPACING)), s3d.Frame((0, 0, 0)), s3d.Frame((0, 0, CUTOUT_SPACING))]
openings = s3d.at(openings, on=opening_frames)
s3d.cut(outer, openings)
s3d.chamfer(outer, CHAMFER_DISTANCE, angle=30)
rib = s3d.at(s3d.box("InternalRib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), y=-HEIGHT / 2 + WALL_THICKNESS + RIB_THICKNESS / 2, z=LENGTH / 2)
s3d.join(outer, rib)