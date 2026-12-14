import sand3d as s3d

ROD_RADIUS = 7.5
ROD_LENGTH = 500.0
END_CHAMFER = 2.0
HOLE_RADIUS = 4.0
HOLE_DEPTH = 20.0
HOLE_POSITIONS = [10.0, 120.0]
SEGMENT_COUNT = 96

rod = s3d.cylinder("Rod", ROD_RADIUS * 2, ROD_LENGTH)
s3d.chamfer(rod, END_CHAMFER, edges="top bottom")
s3d.hole(rod, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=[s3d.Frame((0, 0, z), normal=(1, 0, 0)) for z in HOLE_POSITIONS])