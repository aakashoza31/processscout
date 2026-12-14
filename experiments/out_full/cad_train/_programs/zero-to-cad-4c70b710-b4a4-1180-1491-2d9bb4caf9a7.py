import sand3d as s3d

BEAM_LENGTH = 80.0
BEAM_HEIGHT = 30.0
BEAM_THICKNESS = 6.0
BEAM_EDGE_CHAMFER = 0.6
SOCKET_RADIUS = 5.0
SOCKET_DEPTH = 8.0
SOCKET_CHAMFER = 0.3
GUSSET_LENGTH = 20.0
GUSSET_HEIGHT = 25.0
GUSSET_THICKNESS = 4.0

beam = s3d.extrude("Beam", s3d.poly([(0.6, 0), (79.4, 0), (80, 0.6), (80, 29.4), (79.4, 30), (0.6, 30), (0, 29.4), (0, 0.6)]), BEAM_THICKNESS)
beam = s3d.at(beam, x=-BEAM_LENGTH/2, y=-BEAM_HEIGHT/2)
gusset = s3d.extrude("Gusset", s3d.poly([(0, 0), (GUSSET_THICKNESS, 0), (GUSSET_THICKNESS, GUSSET_HEIGHT)]), GUSSET_THICKNESS)
gusset = s3d.transform(gusset, x=GUSSET_LENGTH, y=-BEAM_HEIGHT/2, z=BEAM_THICKNESS/2-GUSSET_THICKNESS/2, rx=90, rz=90)
s3d.join(beam, gusset)