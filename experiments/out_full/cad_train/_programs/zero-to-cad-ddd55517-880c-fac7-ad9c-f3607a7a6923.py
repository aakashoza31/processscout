import sand3d as s3d

BASE_LENGTH = 60.0
BASE_WIDTH = 40.0
BASE_THICKNESS = 8.0
EXTRUSION_DIAMETER = 20.0
EXTRUSION_HEIGHT = 12.0
FILLET_RADIUS = 2.0
CHAMFER_SIZE = 0.8
M4_CLEARANCE_DIAMETER = 4.5
HOLE_SPACING_X = 30.0
HOLE_SPACING_Y = 20.0

part = s3d.extrude("Part", s3d.rect(BASE_LENGTH, BASE_WIDTH), BASE_THICKNESS)
boss = s3d.at(s3d.extrude("boss", s3d.circle(EXTRUSION_DIAMETER), EXTRUSION_HEIGHT), z=BASE_THICKNESS / 2)
s3d.join(part, boss)
s3d.hole(part, M4_CLEARANCE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER_SIZE, edges="boss.top")
s3d.fillet(part, FILLET_RADIUS, edges="boss.top")