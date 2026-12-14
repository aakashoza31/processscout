import sand3d as s3d

LENGTH = 80
WIDTH = 40
HEIGHT = 15
WALL_THICKNESS = 4
INTERIOR_FILLET = 2
RIB_HEIGHT = 5
RIB_THICKNESS = 3
HOLE_RADIUS = 2
HOLE_DEPTH = 5
HOLE_COUNT = 4

outer = s3d.at(s3d.extrude("Tray", s3d.rect(LENGTH, WIDTH, r=INTERIOR_FILLET), HEIGHT), y=-RIB_THICKNESS / 2)
cavity = s3d.at(s3d.extrude("Cavity", s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS, r=INTERIOR_FILLET), HEIGHT + WALL_THICKNESS), y=-RIB_THICKNESS / 2)
s3d.cut(outer, cavity)
rib = s3d.at(s3d.box("Front rib", LENGTH, RIB_THICKNESS, RIB_HEIGHT), y=WIDTH / 2, z=(HEIGHT - RIB_HEIGHT) / 2)
s3d.join(outer, rib)
s3d.hole(outer, 2 * HOLE_RADIUS, depth=HOLE_DEPTH + WALL_THICKNESS / 2, on=s3d.grid(HOLE_COUNT, 1, (LENGTH - 2 * WALL_THICKNESS) / (HOLE_COUNT + 1), on=outer.face("top")).move(y=WIDTH / 2 - WALL_THICKNESS / 2))