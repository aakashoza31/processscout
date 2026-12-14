import sand3d as s3d

HUB_DIAMETER = 80.0
HUB_THICKNESS = 12.0
WALL_THICKNESS = 4.0
TOOTH_HEIGHT = 10.0
TOOTH_WIDTH = 8.0
NUMBER_OF_TEETH = 12
ROOT_FILLET = 0.5

ROOT_RADIUS = HUB_DIAMETER / 2 - WALL_THICKNESS
hub = s3d.cylinder("Hub", HUB_DIAMETER, HUB_THICKNESS)
cutter = s3d.revolve("Tooth cutter", [(ROOT_RADIUS, 0), (ROOT_RADIUS + TOOTH_HEIGHT, 0), (ROOT_RADIUS, TOOTH_WIDTH / 2)])
hub = s3d.cut(hub, cutter)
hub = s3d.chamfer(hub, ROOT_FILLET, angle=30)