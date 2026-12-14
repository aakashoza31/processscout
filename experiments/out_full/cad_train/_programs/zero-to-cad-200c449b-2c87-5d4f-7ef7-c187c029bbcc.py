import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
RIB_EXTRA = 20.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 5.0
HOLE_DIAMETER = 4.0
TAP_DIAMETER = 3.5
HOLE_COUNT = 3
HOLE_SPACING = 25.0
HOLE_OFFSET = 15.0
CHAMFER_SIZE = 1.0

plate = s3d.at(s3d.box("Plate", LEG_WIDTH, LEG_LENGTH, THICKNESS), x=3.75, y=3.75)
s3d.chamfer(plate, CHAMFER_SIZE)
rib = s3d.at(s3d.box("Rib", RIB_EXTRA, RIB_EXTRA, RIB_HEIGHT), x=-8.75, y=-33.75, z=THICKNESS)
s3d.join(plate, rib)
end_plane = s3d.Frame((-6.25, 3.75, THICKNESS / 2), normal=(0, 1, 0))
s3d.hole(plate, TAP_DIAMETER, depth=THICKNESS + 2 * CHAMFER_SIZE, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=end_plane))
side_plane = s3d.Frame((18.75, 3.75, THICKNESS / 2), normal=(1, 0, 0))
s3d.hole(plate, TAP_DIAMETER, depth=THICKNESS + 2 * CHAMFER_SIZE, on=s3d.grid(1, HOLE_COUNT, 0, HOLE_SPACING, on=side_plane))