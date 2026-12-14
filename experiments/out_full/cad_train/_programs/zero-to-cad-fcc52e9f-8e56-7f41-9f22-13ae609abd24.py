import sand3d as s3d

LENGTH = 80.0
WIDTH = 60.0
HEIGHT = 15.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 8.0
CHAMFER_DISTANCE = 0.8
POCKET_DEPTH = 2.0
OFFSET_OVERLAP = 0.5

inner_length = LENGTH - 2 * WALL_THICKNESS
inner_width = WIDTH - 2 * WALL_THICKNESS
rib_spacing = (inner_length - 2 * RIB_THICKNESS) / 2

shell = s3d.at(s3d.box("Hollow shell", LENGTH, WIDTH, HEIGHT), z=RIB_HEIGHT)
interior = s3d.at(s3d.box("Shell interior cutter", inner_length, inner_width, HEIGHT + WALL_THICKNESS), z=RIB_HEIGHT - WALL_THICKNESS / 2)
s3d.cut(shell, interior)

rib = s3d.box("Rib", RIB_THICKNESS, inner_width, RIB_HEIGHT + OFFSET_OVERLAP)
ribs = s3d.at(rib, on=[s3d.Frame((-rib_spacing, 0, 0)), s3d.Frame((0, 0, 0)), s3d.Frame((rib_spacing, 0, 0))])
s3d.join(shell, ribs)
s3d.chamfer(shell, CHAMFER_DISTANCE, edges="top bottom")