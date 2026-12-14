import sand3d as s3d
import math

HEX_OUTER_DIAMETER = 80.0
WALL_THICKNESS = 2.0
CONDUIT_LENGTH = 100.0
POCKET_RADIUS = 15.0
POCKET_DEPTH = 5.0
SCREW_HOLE_DIAMETER = 4.0
SCREW_HOLE_SPACING = 20.0
SCREW_HOLE_ROWS = 2
SCREW_HOLE_COLUMNS = 3
CHAMFER_DISTANCE = 1.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 5.0
RIB_SPACING = 10.0

outer = s3d.extrude("hexagonal_conduit", s3d.polygon(6, HEX_OUTER_DIAMETER), CONDUIT_LENGTH)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="all")
inner_diameter = HEX_OUTER_DIAMETER - 2 * WALL_THICKNESS / math.cos(math.pi / 6)
inner = s3d.at(s3d.extrude("inner_cavity", s3d.polygon(6, inner_diameter), CONDUIT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, inner)
s3d.hole(outer, 2 * POCKET_RADIUS, depth=POCKET_DEPTH + WALL_THICKNESS, on=outer.face("top"))
s3d.hole(outer, SCREW_HOLE_DIAMETER, depth=2 * WALL_THICKNESS, on=s3d.grid(SCREW_HOLE_COLUMNS, SCREW_HOLE_ROWS, SCREW_HOLE_SPACING, SCREW_HOLE_SPACING).move(z=CONDUIT_LENGTH))
ribs = s3d.at(s3d.box("rib", WALL_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=HEX_OUTER_DIAMETER * 0.42, y=0, z=CONDUIT_LENGTH / 2 - RIB_HEIGHT / 2)
rib_pair = s3d.at(s3d.copy(ribs), y=RIB_SPACING / 2)
rib_other = s3d.at(s3d.copy(ribs), y=-RIB_SPACING / 2)
s3d.join(outer, rib_pair, rib_other)