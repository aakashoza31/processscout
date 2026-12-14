import sand3d as s3d

LENGTH = 100.0
WIDTH = 60.0
HEIGHT = 20.0
WALL_THICKNESS = 5.0
SPLIT_GAP = 2.0
INLET_DIAMETER = 12.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
CHAMFER_SIZE = 0.8

SPLIT_HEIGHT = HEIGHT / 2
CUTTER_DEPTH = HEIGHT + SPLIT_GAP
RIB_SPACING = (LENGTH - 2 * WALL_THICKNESS) / 3
INNER_LENGTH = LENGTH - 2 * WALL_THICKNESS
INNER_WIDTH = WIDTH - 2 * WALL_THICKNESS

housing = s3d.box("membrane_housing", LENGTH, WIDTH, HEIGHT)
inner = s3d.at(s3d.box("inner", INNER_LENGTH, INNER_WIDTH, CUTTER_DEPTH), z=0)
s3d.cut(housing, inner)
inlet = s3d.at(s3d.cylinder("inlet", INLET_DIAMETER, CUTTER_DEPTH), y=WIDTH / 2 - WALL_THICKNESS / 2)
s3d.cut(housing, inlet)
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, INNER_WIDTH, RIB_HEIGHT), on=[s3d.Frame((-RIB_SPACING, 0, 0)), s3d.Frame((RIB_SPACING, 0, 0))])
s3d.join(housing, ribs)
mounts = s3d.grid(2, 2, MOUNT_HOLE_SPACING, WIDTH - WALL_THICKNESS)
mounts = [f.move(y=WALL_THICKNESS / 2) for f in mounts]
s3d.hole(housing, MOUNT_HOLE_DIA, on=mounts, depth=CUTTER_DEPTH)
s3d.split(housing, s3d.Frame((0, 0, SPLIT_HEIGHT)), keep="below")