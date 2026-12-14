import sand3d as s3d
BASE_LENGTH = 80.0
BASE_WIDTH = 50.0
BASE_HEIGHT = 10.0
FIN_HEIGHT = 30.0
FIN_THICKNESS = 3.0
FIN_LENGTH = 20.0
FIN_SPACING = 12.0
STAGGER_OFFSET = 6.0
WEB_THICKNESS = 1.0
TIP_FILLET = 0.5
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_MARGIN = 8.0

base = s3d.box("Base", BASE_LENGTH, BASE_WIDTH, BASE_HEIGHT)
web = s3d.at(s3d.box("Web", WEB_THICKNESS, BASE_WIDTH, BASE_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, web)
fin = s3d.extrude("Fin", s3d.rect(FIN_THICKNESS, FIN_LENGTH, r=TIP_FILLET), FIN_HEIGHT)
cols = int(BASE_WIDTH / FIN_SPACING)
frames = s3d.grid(cols, 1, FIN_SPACING)
row1 = s3d.at(s3d.copy(fin), on=frames, z=BASE_HEIGHT)
row2 = s3d.at(s3d.copy(fin), on=frames.move(x=STAGGER_OFFSET), z=BASE_HEIGHT)
s3d.delete(fin)
s3d.join(base, row1, row2)
px = BASE_LENGTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIAMETER / 2
py = BASE_WIDTH / 2 - MOUNT_HOLE_MARGIN - MOUNT_HOLE_DIAMETER / 2
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=BASE_HEIGHT, on=[s3d.Frame((px, py, 0)), s3d.Frame((-px, py, 0)), s3d.Frame((-px, -py, 0)), s3d.Frame((px, -py, 0))])