import sand3d as s3d
PLATE_WIDTH = 400
PLATE_HEIGHT = 350
PLATE_THICKNESS = 5
CORNER_CHAMFER = 10
LARGE_HOLE_RADIUS = 17
M4_HOLE_RADIUS = 3.3
M3_HOLE_RADIUS = 2.5
M8_HOLE_RADIUS = 6.8
CLEARANCE_HOLE_RADIUS = 5
plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CORNER_CHAMFER), PLATE_THICKNESS)
s3d.hole(plate, 2 * LARGE_HOLE_RADIUS, on=[(-90,25),(90,25)])
# M4 positions around the large-hole group and the lower edge, in centred plate coordinates.
m4_group_a = [(90,47),(112,25),(90,3),(68,25),(-68,25),(-90,47),(-90,3),(-112,25),(6,-165),(6,-150)]
m4_group_b = [(-6,-150),(-6,-165),(-102,75),(150,75),(-102,55),(150,55),(-150,95),(150,95),(-150,165),(150,165)]
s3d.hole(plate, 2 * M4_HOLE_RADIUS, on=m4_group_a)
s3d.hole(plate, 2 * M4_HOLE_RADIUS, on=m4_group_b)
# Four in-board M3 holes from the lower circular layout; source coordinates rounded to 0.01 mm.
m3_points = [(-167.82,70.51),(-12.18,70.51),(12.18,70.51),(167.82,70.51)]
s3d.hole(plate, 2 * M3_HOLE_RADIUS, on=m3_points)
slot = s3d.extrude("slot", s3d.slot(30, 10), PLATE_THICKNESS + 4)
slot = s3d.at(slot, z=-2, rz=90)
s3d.cut(plate, s3d.at(slot, x=-106, y=-140), s3d.at(s3d.copy(slot), x=74, y=-140))