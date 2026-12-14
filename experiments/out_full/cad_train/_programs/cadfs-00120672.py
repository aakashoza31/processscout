import sand3d as s3d

PLATE_WIDTH = 93.98
PLATE_LENGTH = 152.4
PLATE_THICKNESS = 12.7
RECESS_X0 = 5.715
RECESS_X1 = 88.265
RECESS_Y0 = 82.55
RECESS_Y1 = 139.7
RECESS_DEPTH = 10.16
PAD_WIDTH = 12.7
PAD_DEPTH = 12.7
PAD_HEIGHT = 6.1722
HOLE_OFFSET = 3.302
HOLE_RADIUS = 1.524
FRONT_RECESS_X0 = 38.4175
FRONT_RECESS_X1 = 55.5625
FRONT_RECESS_Y0 = 38.1
FRONT_RECESS_Y1 = 88.9

plate = s3d.box("Part", PLATE_WIDTH, PLATE_LENGTH, PLATE_THICKNESS)
plate = s3d.at(plate, x=0, y=0)
rear = s3d.extrude("Rear recess tool", s3d.rect(RECESS_X1-RECESS_X0, RECESS_Y1-RECESS_Y0), RECESS_DEPTH+1)
rear = s3d.at(rear, x=(RECESS_X0+RECESS_X1)/2-PLATE_WIDTH/2, y=(RECESS_Y0+RECESS_Y1)/2-PLATE_LENGTH/2, z=PLATE_THICKNESS-RECESS_DEPTH)
s3d.cut(plate, rear)
floor_z = PLATE_THICKNESS-RECESS_DEPTH
pad_x_left = RECESS_X0+PAD_WIDTH/2-PLATE_WIDTH/2
pad_x_right = RECESS_X1-PAD_WIDTH/2-PLATE_WIDTH/2
pad_y_front = RECESS_Y0+PAD_DEPTH/2-PLATE_LENGTH/2
pad_y_back = RECESS_Y1-PAD_DEPTH/2-PLATE_LENGTH/2
pads = s3d.at(s3d.box("Pad", PAD_WIDTH, PAD_DEPTH, PAD_HEIGHT), on=s3d.grid(2, 2, pad_x_right-pad_x_left, pad_y_back-pad_y_front).move(x=(pad_x_left+pad_x_right)/2, y=(pad_y_front+pad_y_back)/2, z=floor_z))
s3d.join(plate, pads)
hole_x_left = RECESS_X0+PAD_WIDTH/2+HOLE_OFFSET-PLATE_WIDTH/2
hole_x_right = RECESS_X1-PAD_WIDTH/2-HOLE_OFFSET-PLATE_WIDTH/2
hole_y_front = RECESS_Y0+PAD_DEPTH/2+HOLE_OFFSET-PLATE_LENGTH/2
hole_y_back = RECESS_Y1-PAD_DEPTH/2-HOLE_OFFSET-PLATE_LENGTH/2
s3d.hole(plate, 2*HOLE_RADIUS, on=s3d.grid(2, 2, hole_x_right-hole_x_left, hole_y_back-hole_y_front).move(x=(hole_x_left+hole_x_right)/2, y=(hole_y_front+hole_y_back)/2, z=floor_z), depth=PAD_HEIGHT+2)
front = s3d.extrude("Front recess tool", s3d.rect(FRONT_RECESS_X1-FRONT_RECESS_X0, FRONT_RECESS_Y1-FRONT_RECESS_Y0), RECESS_DEPTH+1)
front = s3d.at(front, x=(FRONT_RECESS_X0+FRONT_RECESS_X1)/2-PLATE_WIDTH/2, y=(FRONT_RECESS_Y0+FRONT_RECESS_Y1)/2-PLATE_LENGTH/2, z=floor_z)
s3d.cut(plate, front)