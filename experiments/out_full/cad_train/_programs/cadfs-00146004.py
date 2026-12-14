import sand3d as s3d

ROD_LENGTH = 254.0
ROD_RADIUS = 6.35
HOLE_SPACING = 9.525
HOLE_DIAMETER = 3.175
END_FILLET = 0.794
GROOVE_HALF_LENGTH = 25.4
GROOVE_WIDTH = 25.4
GROOVE_DEPTH = 3.175

rod = s3d.cylinder("Part", ROD_RADIUS * 2, ROD_LENGTH)
s3d.fillet(rod, END_FILLET, edges=["top", "bottom"])
rod = s3d.at(rod, x=-ROD_LENGTH / 2, y=0, z=ROD_RADIUS, ry=90)
hole_frames = s3d.grid(2, 1, HOLE_SPACING * 2, on=s3d.Frame((0, 0, ROD_RADIUS), normal=(0, 1, 0)))
s3d.hole(rod, HOLE_DIAMETER, on=hole_frames)
groove = s3d.at(s3d.box("groove", GROOVE_HALF_LENGTH * 2, GROOVE_WIDTH, GROOVE_DEPTH + ROD_RADIUS), z=ROD_RADIUS - GROOVE_DEPTH)
s3d.cut(rod, groove)