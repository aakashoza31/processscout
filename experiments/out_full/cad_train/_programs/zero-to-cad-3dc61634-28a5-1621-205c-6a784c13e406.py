import sand3d as s3d

INLET_DIAMETER = 30.0
OUTLET_DIAMETER = 60.0
TOTAL_LENGTH = 80.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 1.0
PERFORATION_DIAMETER = 3.0
PERFORATION_SPACING = 20.0
HOLE_STEP_Z = 20.0

housing = s3d.revolve("AirFilterHousing", [(16.0, 0.0), (17.0, 0.0), (18.0, 1.0), (33.0, 80.0), (30.0, 80.0), (15.0, 0.0)])

def perforations(z, radius, count):
    frames = s3d.ring(count, radius - WALL_THICKNESS / 2.0).move(z=z).turn(ry=90)
    s3d.hole(housing, PERFORATION_DIAMETER, depth=WALL_THICKNESS * 4.0, on=frames)

perforations(0.0, 18.0, 6)
perforations(20.0, 21.75, 6)
perforations(40.0, 25.5, 8)
perforations(60.0, 29.25, 9)
perforations(80.0, 33.0, 10)