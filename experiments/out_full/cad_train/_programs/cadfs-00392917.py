import sand3d as s3d

PLATE_WIDTH = 60.0
PLATE_DEPTH = 75.0
PLATE_THICKNESS = 10.0
HOLE_X = 23.5
HOLE_Y = 30.0
HOLE_DIAMETER = 6.5
POCKET_WIDTH = 52.0
POCKET_DEPTH = 34.0
POCKET_FLOOR = 4.0
POCKET_DEPTH_CUT = PLATE_THICKNESS - POCKET_FLOOR
ISLAND_HEIGHT = POCKET_DEPTH_CUT + 3.0


def island(x, y, angle):
    tool = s3d.extrude("island cutter", s3d.rect(11.0, 8.0), ISLAND_HEIGHT)
    s3d.fillet(tool, 3.0)
    return s3d.at(tool, x=x, y=y, z=POCKET_FLOOR - 1.0, rz=angle)

plate = s3d.box("plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))
pocket = s3d.extrude("pocket tool", s3d.rect(POCKET_WIDTH, POCKET_DEPTH), POCKET_DEPTH_CUT + 2.0)
s3d.fillet(pocket, 2.5)
s3d.at(pocket, z=POCKET_FLOOR - 1.0)
cutters = [island(-11.0, 10.5, 0.20), island(1.0, 12.0, -0.15), island(12.0, 7.0, 0.35), island(11.0, -8.5, -0.25), island(-1.5, -12.0, 0.10), island(-12.0, -6.0, -0.35), s3d.at(s3d.cylinder("center island cutter", 9.0, ISLAND_HEIGHT), z=POCKET_FLOOR - 1.0)]
s3d.cut(pocket, *cutters)
s3d.cut(plate, pocket)
s3d.soften(plate, 0.35)
