import sand3d as s3d

LENGTH = 80.0
OUTER_RADIUS = 15.0
INNER_RADIUS = 10.0
WALL_THICKNESS = OUTER_RADIUS - INNER_RADIUS
CORRUGATION_RADIUS = 3.0
CORRUGATION_SPACING = 12.0
CORRUGATION_COUNT = int(LENGTH / CORRUGATION_SPACING)
HOLE_DIAMETER = 4.0
HOLE_SPACING_Y = 8.0
HOLE_ROWS = 2
CHAMFER_SIZE = 1.0
INLET_DIAMETER = 12.0

part = s3d.tube("Hollow cylinder", OUTER_RADIUS * 2, INNER_RADIUS * 2, LENGTH)
s3d.hole(part, HOLE_DIAMETER, depth=WALL_THICKNESS * 2, on=[s3d.Frame((8.5, 0, -40), normal=(1, 0, 0)), s3d.Frame((16.5, 0, -40), normal=(1, 0, 0)), s3d.Frame((8.5, 0, -28), normal=(1, 0, 0)), s3d.Frame((16.5, 0, -28), normal=(1, 0, 0)), s3d.Frame((8.5, 0, -16), normal=(1, 0, 0)), s3d.Frame((16.5, 0, -16), normal=(1, 0, 0)), s3d.Frame((8.5, 0, -4), normal=(1, 0, 0)), s3d.Frame((16.5, 0, -4), normal=(1, 0, 0)), s3d.Frame((8.5, 0, 8), normal=(1, 0, 0)), s3d.Frame((16.5, 0, 8), normal=(1, 0, 0)), s3d.Frame((8.5, 0, 20), normal=(1, 0, 0)), s3d.Frame((16.5, 0, 20), normal=(1, 0, 0)), s3d.Frame((8.5, 0, 32), normal=(1, 0, 0)), s3d.Frame((16.5, 0, 32), normal=(1, 0, 0))])
s3d.hole(part, CORRUGATION_RADIUS * 2, depth=WALL_THICKNESS * 2, on=[s3d.Frame((12, 0, -34), normal=(0, -1, 0)), s3d.Frame((12, 0, -22), normal=(0, -1, 0)), s3d.Frame((12, 0, -10), normal=(0, -1, 0)), s3d.Frame((12, 0, 2), normal=(0, -1, 0)), s3d.Frame((12, 0, 14), normal=(0, -1, 0)), s3d.Frame((12, 0, 26), normal=(0, -1, 0)), s3d.Frame((12, 0, 38), normal=(0, -1, 0))])
s3d.chamfer(part, CHAMFER_SIZE, edges="top")