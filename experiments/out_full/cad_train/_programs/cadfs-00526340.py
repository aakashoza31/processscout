import sand3d as s3d

BAR_WIDTH = 60
BAR_HEIGHT = 60
EXTRUSION_DEPTH = 904
EXTRUSION_OFFSET = 25
HOLE_DIAMETER = 5.5
SIDE_HOLE_X = 150
SIDE_HOLE_Z_LOW = 15
SIDE_HOLE_Z_HIGH = 45

bar = s3d.extrude("Bar", s3d.rect(BAR_WIDTH, BAR_HEIGHT), EXTRUSION_DEPTH)
s3d.hole(bar, HOLE_DIAMETER, on=s3d.grid(2, 2, BAR_WIDTH - 2 * 15, BAR_HEIGHT - 2 * 15))
side_frames = [s3d.Frame((z - BAR_HEIGHT / 2, 0, SIDE_HOLE_X), normal=(0, 1, 0)) for z in (SIDE_HOLE_Z_LOW, SIDE_HOLE_Z_HIGH)]
s3d.hole(bar, HOLE_DIAMETER, on=side_frames)
bar = s3d.transform(bar, ry=90, z=BAR_HEIGHT / 2, x=-EXTRUSION_DEPTH / 2)