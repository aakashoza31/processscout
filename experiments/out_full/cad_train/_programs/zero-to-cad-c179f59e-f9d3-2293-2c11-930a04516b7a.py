import sand3d as s3d

LEG_WIDTH = 15.0
LEG_LENGTH_LONG = 80.0
LEG_LENGTH_SHORT = 60.0
PLATE_THICKNESS = 10.0
WALL_THICKNESS = 5.0
RIB_THICKNESS = 5.0
RIB_HEIGHT = 10.0
COUNTERBORE_CLEARANCE = 3.0
COUNTERBORE_DIAMETER = 5.0
COUNTERBORE_DEPTH = 4.0
CHAMFER_SIZE = 2.0

outer = s3d.extrude("outer", s3d.poly([(-40, -30), (40, -30), (40, -15), (-25, -15), (-25, 30), (-40, 30)]), PLATE_THICKNESS)
s3d.chamfer(outer, CHAMFER_SIZE)
inner_long = s3d.at(s3d.box("inner_long", LEG_LENGTH_LONG - 2 * WALL_THICKNESS, LEG_WIDTH - 2 * WALL_THICKNESS, PLATE_THICKNESS), x=0, y=-22.5, z=5)
inner_short = s3d.at(s3d.box("inner_short", LEG_WIDTH - 2 * WALL_THICKNESS, LEG_LENGTH_SHORT - 2 * WALL_THICKNESS, PLATE_THICKNESS), x=-32.5, y=0, z=5)
inner = s3d.merge(inner_long, inner_short)
s3d.cut(outer, inner)
rib = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, PLATE_THICKNESS), x=-32.5, y=-20, z=5)
s3d.join(outer, rib)
top = s3d.Frame((-20, -27.5, PLATE_THICKNESS), normal=(0, 0, 1))
s3d.hole(outer, COUNTERBORE_CLEARANCE, depth=PLATE_THICKNESS, on=top, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))