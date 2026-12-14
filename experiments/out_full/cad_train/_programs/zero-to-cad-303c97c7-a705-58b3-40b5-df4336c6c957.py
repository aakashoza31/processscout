import sand3d as s3d

CHUTE_LENGTH = 80.0
CHUTE_WIDTH = 40.0
CHUTE_HEIGHT = 30.0
WALL_THICKNESS = 3.0
RIB_HEIGHT = 6.0
RIB_WIDTH = 4.0
RIB_SPACING = 10.0
PILOT_HOLE_DIAMETER = 4.0
PILOT_HOLE_SPACING = 15.0
CHAMFER_DISTANCE = 1.0

chute = s3d.extrude("Chute", s3d.rect(CHUTE_LENGTH, CHUTE_WIDTH, chamfer=CHAMFER_DISTANCE), CHUTE_HEIGHT)
cavity = s3d.at(s3d.box("Cavity", CHUTE_LENGTH - 2 * WALL_THICKNESS, CHUTE_WIDTH - 2 * WALL_THICKNESS, CHUTE_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(chute, cavity)
rib_count = int((CHUTE_LENGTH - 2 * WALL_THICKNESS) // RIB_SPACING) + 1
rib = s3d.box("Rib", RIB_WIDTH, CHUTE_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT + WALL_THICKNESS / 1000)
ribs = s3d.at(rib, on=s3d.grid(rib_count, 1, RIB_SPACING).move(x=-2))
ribs = s3d.at(ribs, z=WALL_THICKNESS - WALL_THICKNESS / 200)
s3d.join(chute, ribs)
pilot_hole_count = int((CHUTE_LENGTH - 2 * WALL_THICKNESS) // PILOT_HOLE_SPACING) + 1
s3d.hole(chute, PILOT_HOLE_DIAMETER, on=s3d.grid(pilot_hole_count, 1, PILOT_HOLE_SPACING).move(z=CHUTE_HEIGHT), depth=WALL_THICKNESS)
