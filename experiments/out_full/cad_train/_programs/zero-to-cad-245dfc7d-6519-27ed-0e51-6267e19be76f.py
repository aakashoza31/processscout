import sand3d as s3d

BODY_DIAMETER = 80.0
BODY_LENGTH = 100.0
SHELL_THICKNESS = 5.0
PORT_RADIUS = 12.0
PORT_DEPTH = 20.0
PORT_WIDTH = 30.0
PORT_HEIGHT = 20.0
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 8.0
MOUNT_HOLE_DIAM = 6.0
MOUNT_HOLE_OFFSET = 30.0
FILLET_RADIUS = 3.0

body_radius = BODY_DIAMETER / 2
flange_radius = body_radius + FLANGE_WIDTH
inner_radius = body_radius - SHELL_THICKNESS
cutter_extra = SHELL_THICKNESS * 2

body = s3d.cylinder("Body", BODY_DIAMETER, BODY_LENGTH)
cavity = s3d.cylinder("Shell cavity", 2 * inner_radius, BODY_LENGTH - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(body, cavity)

flange = s3d.extrude("Flange", s3d.circle(2 * flange_radius), FLANGE_THICKNESS)
s3d.hole(flange, BODY_DIAMETER)
flange_top = s3d.at(s3d.copy(flange), z=BODY_LENGTH-FLANGE_THICKNESS)
s3d.at(flange, z=0)
s3d.join(body, flange, flange_top)
s3d.hole(body, MOUNT_HOLE_DIAM, on=s3d.grid(2, 2, 2*MOUNT_HOLE_OFFSET, 2*MOUNT_HOLE_OFFSET))
s3d.hole(body, MOUNT_HOLE_DIAM, on=s3d.grid(2, 2, 2*MOUNT_HOLE_OFFSET, 2*MOUNT_HOLE_OFFSET).move(z=BODY_LENGTH-FLANGE_THICKNESS))

port = s3d.box("Port recess", PORT_DEPTH + cutter_extra, PORT_WIDTH, PORT_HEIGHT)
port = s3d.at(port, x=BODY_DIAMETER/2-PORT_DEPTH/2+cutter_extra/2, y=0, z=BODY_LENGTH/2-PORT_HEIGHT/2)
s3d.cut(body, port)
port_bore = s3d.cylinder("Through port", 2*PORT_RADIUS, BODY_DIAMETER+2*SHELL_THICKNESS)
port_bore = s3d.at(port_bore, x=BODY_DIAMETER/2+SHELL_THICKNESS, y=0, z=0, ry=90)
s3d.cut(body, port_bore)