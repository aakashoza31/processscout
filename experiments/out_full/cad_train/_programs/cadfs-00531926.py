import sand3d as s3d

ROD_DIAMETER = 25.4
MAIN_LENGTH = 13462
SIDE_LENGTH = 609.6
UPRIGHT_LENGTH = 508
FRONT_OFFSET = 1.46

main = s3d.cylinder("Main extrusion", ROD_DIAMETER, MAIN_LENGTH)
main = s3d.at(main, x=-MAIN_LENGTH / 2, y=SIDE_LENGTH / 2, z=FRONT_OFFSET + ROD_DIAMETER / 2, ry=90)
side = s3d.cylinder("Front extrusion", ROD_DIAMETER, SIDE_LENGTH)
side = s3d.at(side, x=-MAIN_LENGTH / 2, y=SIDE_LENGTH / 2, z=ROD_DIAMETER / 2, rx=90)
upright = s3d.cylinder("Top extrusion", ROD_DIAMETER, UPRIGHT_LENGTH)
upright = s3d.at(upright, x=-MAIN_LENGTH / 2, y=-SIDE_LENGTH / 2, z=FRONT_OFFSET + ROD_DIAMETER / 2)
s3d.join(main, side, upright)