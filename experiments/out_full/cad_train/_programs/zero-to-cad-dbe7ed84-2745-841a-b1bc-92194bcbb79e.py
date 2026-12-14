import sand3d as s3d

OVERALL_LENGTH = 80.0
OVERALL_HEIGHT = 40.0
OVERALL_THICKNESS = 15.0
RIB_HEIGHT = 20.0
RIB_THICKNESS = 8.0
WALL_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 4.0
HOLE_SPACING = 30.0
HOLE_COUNT = 2

base = s3d.at(s3d.box("base", OVERALL_LENGTH, OVERALL_HEIGHT, OVERALL_THICKNESS), x=-6, y=-8)
rib_profile = s3d.poly([(0, 0), (RIB_THICKNESS, 0), (0, RIB_HEIGHT)])
rib = s3d.extrude("rib", rib_profile, OVERALL_THICKNESS)
ribs = s3d.at(rib, on=s3d.grid(2, 2, OVERALL_LENGTH - RIB_THICKNESS, OVERALL_HEIGHT - RIB_THICKNESS))
ribs = s3d.at(ribs, x=-6, y=-8)
s3d.join(base, ribs)
cavity = s3d.at(s3d.extrude("cavity", s3d.rect(OVERALL_LENGTH - 2 * WALL_THICKNESS, OVERALL_HEIGHT - 2 * WALL_THICKNESS), OVERALL_THICKNESS - 2 * WALL_THICKNESS), z=WALL_THICKNESS, x=-6, y=-8)
s3d.cut(base, cavity)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING).move(x=-2, y=-8))
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=45)
