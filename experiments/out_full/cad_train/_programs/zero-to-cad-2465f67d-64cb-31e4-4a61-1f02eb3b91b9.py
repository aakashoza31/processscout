import sand3d as s3d

RAIL_LENGTH = 100.0
RAIL_HEIGHT = 30.0
RAIL_BASE_WIDTH = 20.0
RAIL_TOP_WIDTH = 12.0
HOLE_DIAMETER = 5.0
HOLE_POSITION_Y = RAIL_HEIGHT / 2.0
CHAMFER_SIZE = 1.0
RIB_WIDTH = 3.2

section = s3d.Frame((-RAIL_LENGTH / 2, -RAIL_HEIGHT / 2, RAIL_HEIGHT / 2), normal=(1, 0, 0), up=(0, 0, 1))
rail = s3d.extrude("rail", s3d.poly([(0, -RAIL_BASE_WIDTH / 2), (0, RAIL_BASE_WIDTH / 2), (RAIL_HEIGHT, RAIL_TOP_WIDTH / 2), (RAIL_HEIGHT, -RAIL_TOP_WIDTH / 2)]), RAIL_LENGTH, on=section)
rib = s3d.extrude("rib", s3d.rect(RIB_WIDTH, RAIL_HEIGHT), RAIL_LENGTH, on=section.move(x=RAIL_HEIGHT / 2, y=0))
s3d.join(rail, rib)
s3d.hole(rail, HOLE_DIAMETER, on=s3d.Frame((-RAIL_LENGTH / 2, 0, RAIL_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))
s3d.chamfer(rail, CHAMFER_SIZE, angle=1)
