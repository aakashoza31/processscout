import sand3d as s3d
BASE_OUTER_RADIUS = 30.0
TOP_OUTER_RADIUS = 45.0
INNER_RADIUS = 20.0
HEIGHT = 80.0
STEP_HEIGHT = 10.0
FIN_THICKNESS = 2.0
FIN_DEPTH = 8.0
FIN_HEIGHT = HEIGHT - 10.0
FIN_COUNT = 8
PLUG_OUTER = 8.0
PLUG_HEIGHT = 15.0
PLUG_CHAMFER = 0.5
PLUG_HOLE_DIAMETER = 4.0
outer = s3d.loft("outer", s3d.at(s3d.circle(BASE_OUTER_RADIUS*2), z=0), s3d.at(s3d.circle(TOP_OUTER_RADIUS*2), z=HEIGHT))
inner = s3d.extrude("inner", s3d.circle(INNER_RADIUS*2), HEIGHT)
s3d.cut(outer, inner)
body = outer
fin = s3d.box("fin", FIN_DEPTH, FIN_THICKNESS, FIN_HEIGHT)
fins = s3d.at(fin, on=s3d.ring(FIN_COUNT, TOP_OUTER_RADIUS-FIN_DEPTH/2))
s3d.join(body, fins)
plug = s3d.at(s3d.cylinder("plug", PLUG_OUTER*2, PLUG_HEIGHT), z=HEIGHT)
s3d.chamfer(plug, PLUG_CHAMFER, edges="top", angle=45)
s3d.join(body, plug)
s3d.hole(body, PLUG_HOLE_DIAMETER, on=(0,0))